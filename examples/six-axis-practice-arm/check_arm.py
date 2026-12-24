"""Checks for six_axis_arm.py. Usage: check_arm.py overlap|insert|assemble|sweep|grip|load|kinematics"""
import itertools, math, sys
import numpy as np
import six_axis_arm as A
from build123d import Pos

LINKS = A.build()
PARTS = [(n, name, s, kind, A.grams(s, kind, m)) for n, ps in LINKS.items() for name, s, kind, m in ps]
IDENT = np.eye(4)


def rot(point, axis, deg):
    a, c, s = np.array(axis, float), math.cos(math.radians(deg)), math.sin(math.radians(deg))
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    R = np.eye(3) + s * K + (1 - c) * K @ K
    T = np.eye(4); T[:3, :3] = R; T[:3, 3] = np.array(point) - R @ np.array(point)
    return T


def chain(q):
    """World transform of links 0..6 for joint angles q (deg)."""
    out = [IDENT]
    for (_, p, ax, _), a in zip(A.JOINTS, q):
        out.append(out[-1] @ rot(p, ax, a))
    return out


def common(a, b):
    ba, bb = a.bounding_box(), b.bounding_box()
    if any(getattr(ba.max, k) < getattr(bb.min, k) or getattr(bb.max, k) < getattr(ba.min, k) for k in "XYZ"):
        return 0.0
    c = a & b
    if c is None: return 0.0
    try: return sum(s.volume for s in c.solids())
    except AttributeError: return sum(s.volume for x in c for s in x.solids())


# A horn is a plain disc here, so it always overlaps the spline it sits on.
# The turntable sits on the inner ring of the base bearing, so those two always touch.
def expected(a, b):
    x, y = sorted((a, b))
    if (x, y) == ("bearing_J1", "turntable"): return True
    return x.startswith("horn") and y.startswith("servo") and x.split("_")[1] == y.split("_")[1]


def overlap():
    bad = 0
    for (_, a, sa, *_), (_, b, sb, *_) in itertools.combinations(PARTS, 2):
        v = common(sa, sb)
        if v > 0.05:
            print(f"  {a} / {b}: {v:.2f} mm3", "(spline in horn, expected)" if expected(a, b) else "<<< PROBLEM")
            bad += not expected(a, b)
    print("home pose overlaps that should not be there:", bad)


def insert():
    """Slide each servo out of its own link, before the horn side is fitted."""
    own = {"servo_J1": ("base", (0, 0, 1)), "servo_J2": ("turntable", (0, 1, 0)), "servo_J3": ("upper_arm", (0, 1, 0)),
           "servo_J4": ("forearm_lower", (0, 0, 1)), "servo_J5": ("forearm_upper", (0, 1, 0)),
           "servo_J6": ("wrist", (0, 0, 1)), "servo_grip": ("gripper_base", (0, -1, 0))}
    S = {p[1]: p[2] for p in PARTS}
    for sv, (host, d) in own.items():
        worst = max((common(Pos(*(k * i for k in d)) * S[sv], S[host]), i) for i in range(0, 46, 3))
        print(f"  {sv} out of {host}: worst overlap {worst[0]:.2f} mm3 at {worst[1]} mm", "ok" if worst[0] < .05 else "<<< PROBLEM")


def assemble():
    """Can a driver reach the horn screws, and does each yoke slide over its servo before the cap goes on?"""
    S = {p[1]: p[2] for p in PARTS}
    for part, s, z0, z1 in (("turntable", A.BIG, A.Z_J1 + 4, A.Z_J2 + 60), ("forearm_upper", A.MINI, A.Z_J4 + 3, A.Z_J5 + 60)):
        z_open = z1 - 60 - s["shaft"]                      # inside the empty servo pocket
        v = sum(common(A.cyl(3.5, z0 + .1, z_open, x, y), S[part]) for x, y in A.horn_screw_xy(s))
        print(f"  driver to the horn screws of {part}: {v:.2f} mm3 in the way", "ok" if v < .05 else "<<< PROBLEM")
    for n, yoke, hosts in ((2, "upper_arm", ("turntable", "servo_J2")), (3, "forearm_lower", ("upper_arm", "servo_J3")),
                           (5, "wrist", ("forearm_upper", "servo_J5"))):
        v = max(common(Pos(0, y, 0) * S[yoke], S[h]) for y in range(0, 61, 3) for h in hosts)
        print(f"  {yoke} sliding over its servo: worst overlap {v:.2f} mm3", "ok" if v < .05 else "<<< PROBLEM")


def objects():
    import trimesh, fcl
    objs = []
    for n, name, s, kind, _ in PARTS:
        V, T = s.tessellate(0.1, 0.3)
        m = trimesh.Trimesh([tuple(v) for v in V], T)
        b = fcl.BVHModel(); b.beginModel(len(m.vertices), len(m.faces)); b.addSubModel(m.vertices, m.faces); b.endModel()
        objs.append((n, name, fcl.CollisionObject(b, fcl.Transform())))
    return objs


def hits(objs, T, first=False):
    import fcl
    for n, _, o in objs:
        o.setTransform(fcl.Transform(T[n][:3, :3], T[n][:3, 3]))
    out = []
    for (n, a, oa), (m, b, ob) in itertools.combinations(objs, 2):
        if n == m or expected(a, b): continue
        if fcl.collide(oa, ob, fcl.CollisionRequest(), fcl.CollisionResult()):
            out.append((a, b))
            if first: break
    return out


def sweep():
    objs = objects()
    print("  home, parts of different links touching:", hits(objs, chain([0] * 6)))
    lim = []
    for j, (name, *_) in enumerate(A.JOINTS):
        ends = []
        for sgn in (-1, 1):
            why, a = "", 0
            while a < 180:
                q = [0] * 6; q[j] = sgn * (a + 1)
                h = hits(objs, chain(q))
                if h: why = f" stopped by {h[0][0]} / {h[0][1]}"; break
                a += 1
            ends.append((sgn * a, why))
        lim.append((ends[0][0], ends[1][0]))
        print(f"  {name}: {ends[0][0]} to {ends[1][0]} deg clear; {ends[0][1]} |{ends[1][1]}")
    rng = np.random.default_rng(1)
    corners = [np.array([tuple(v) for v in s.tessellate(1.0, 0.6)[0]]) for _, _, s, _, _ in PARTS]
    lo = np.array([max(-85, l[0] + 3) for l in lim]); hi = np.array([min(85, l[1] - 3) for l in lim])
    N, bad, table, pairs = 1500, 0, 0, {}
    for q in rng.uniform(lo, hi, (N, 6)):
        T = chain(q)
        h = hits(objs, T)
        table += min((T[n][2, :3] @ cs.T + T[n][2, 3]).min() for (n, *_), cs in zip(objs, corners) if n > 1) < 0
        if h:
            bad += 1
            for p in h: pairs[p] = pairs.get(p, 0) + 1
    print(f"  random poses going below the table top: {table} of {N}")
    print("  servo limits used:", list(zip(lo.tolist(), hi.tolist())))
    print(f"  random poses with self-collision: {bad} of {N}", sorted(pairs.items(), key=lambda x: -x[1])[:6])


def grip():
    S = {p[1]: p[2] for p in PARTS}
    from build123d import Rot
    turn = lambda s, x, z, a: Pos(x, 0, z) * Rot(0, a, 0) * Pos(-x, 0, -z) * s
    zl = A.Z_G + A.LINK_DZ
    for th in range(0, 56, 5):
        t = math.radians(th); mv = {}
        for side, w in ((-1, "left"), (1, "right")):
            mv["crank_" + w] = turn(S["crank_" + w], side * A.G, A.Z_G, side * th)
            mv["link_" + w] = turn(S["link_" + w], side * (A.G + A.LINK_DX), zl, side * th)
            mv["finger_" + w] = Pos(side * A.CRANK * math.sin(t), 0, A.CRANK * (math.cos(t) - 1)) * S["finger_" + w]
        names = list(mv) + ["gripper_base", "servo_grip", "wrist", "servo_J6"]
        allp = {**mv, **{k: S[k] for k in names[-4:]}}
        # the servo horn turns with the left crank and is round, so it is covered by the crank recess
        bad = [(a, b, round(v, 2)) for a, b in itertools.combinations(names, 2) if (v := common(allp[a], allp[b])) > .05]
        print(f"  crank {th:2d} deg: opening {2 * A.CRANK * math.sin(t) + .5:4.1f} mm, tips drop {A.CRANK * (1 - math.cos(t)):4.1f} mm", bad or "clear")


def load():
    print("  arm straight out sideways, torque about each pitch axis, catalogue stall torque at 4.8 V")
    tcp = A.Z_TCP
    for z, first, s, nm in ((A.Z_J2, 2, A.BIG, "J2"), (A.Z_J3, 3, A.BIG, "J3"), (A.Z_J5, 5, A.MINI, "J5")):
        own = sum(g * (p.center().Z - z) for n, _, p, _, g in PARTS if n >= first) / 1e4     # g*mm -> kg*cm
        for pay in (0, 50, 100):
            t = own + pay * (tcp - z) / 1e4
            print(f"  {nm} payload {pay:3d} g: {t:4.2f} kg.cm = {100 * t / s['torque']:3.0f}% of {s['torque']}")
        print(f"     payload at 40% of stall: {(0.4 * s['torque'] - own) * 1e4 / (tcp - z):.0f} g, own weight only {own:.2f}")
    tot = {}
    for n, _, _, k, g in PARTS: tot[k] = tot.get(k, 0) + g
    print("  mass g:", {k: round(v) for k, v in tot.items()}, "total", round(sum(tot.values())))


def solve(T):
    """Joint angles (deg) for a tool pose. J4, J5 and J6 meet at one point, so position and turning split."""
    a, b, d = A.L1, A.L2, A.Z_TCP - A.Z_J5
    w = T[:3, 3] - d * T[:3, 2]; sols = []
    R = lambda ax, t: rot((0, 0, 0), ax, math.degrees(t))[:3, :3]
    for flip in (0, math.pi):
        q1 = math.atan2(w[1], w[0]) + flip
        x, z = w[0] * math.cos(q1) + w[1] * math.sin(q1), w[2] - A.Z_J2
        c = (x * x + z * z - a * a - b * b) / (2 * a * b)
        if abs(c) > 1: continue
        for s3 in (1, -1):
            q3 = s3 * math.acos(c)
            q2 = math.atan2(x, z) - math.atan2(b * math.sin(q3), a + b * math.cos(q3))
            W = (R(A.UP, q1) @ R(A.Y, q2 + q3)).T @ T[:3, :3]
            for s5 in (1, -1):
                q5 = s5 * math.acos(max(-1, min(1, W[2, 2])))
                q4, q6 = math.atan2(s5 * W[1, 2], s5 * W[0, 2]), math.atan2(s5 * W[2, 1], -s5 * W[2, 0])
                sols.append([(math.degrees(q) + 180) % 360 - 180 for q in (q1, q2, q3, q4, q5, q6)])
    return sols


def kinematics():
    rng = np.random.default_rng(2); H = np.eye(4); H[2, 3] = A.Z_TCP
    worst = miss = 0; N = 2000
    for q in rng.uniform(-85, 85, (N, 6)):
        T = chain(q)[-1] @ H
        sols = solve(T)
        e = max(np.abs(chain(s)[-1] @ H - T).max() for s in sols); worst = max(worst, e)
        miss += not any(np.abs(np.array(s) - q).max() < 1e-4 for s in sols)
    print(f"  {N} random poses solved backwards: largest error {worst:.1e} mm, original pose missed {miss} times")
    print(f"  reach from the shoulder {A.L1 + A.L2 + A.Z_TCP - A.Z_J5:.0f} mm, wrist centre {A.L1 + A.L2:.0f} mm")


if __name__ == "__main__":
    globals()[sys.argv[1]]()
