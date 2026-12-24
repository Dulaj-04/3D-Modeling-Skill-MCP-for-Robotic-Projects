"""Practice six-axis servo arm (3 x MG996R, 4 x MG90S), parametric build123d model.

Every part is drawn in the home pose, with the arm pointing straight up, in world coordinates (mm).
Joint axes come first (see JOINTS); parts are built around them. Not a print-ready design:
servo sizes are Tower Pro catalogue values plus a few marked as assumed, not measured parts.
"""
import math
from build123d import (Align, Axis, Box, Circle, Cylinder, Compound, Location, Plane, Polyline,
                       Pos, Rot, extrude, make_face, export_step, fillet)

# --- bought parts --------------------------------------------------------------------------
# height = bottom of case to top of spline, ear_z = bottom of case to underside of ears.
# Tower Pro product pages give the case, ear length and heights. "assumed" values need calipers.
BIG = dict(name="MG996R", length=40.9, width=20.0, case=37.0, height=42.7, ear_z=26.8, ear_len=54.0,
           ear_t=2.5, shaft=10.4, holes=(49.5, 10.0), pilot=2.5, spline=5.9, mass=55.0,
           torque=9.4, horn_d=21.0, horn_t=2.5, horn_bolt_r=7.5)   # assumed: shaft, holes, horn
MINI = dict(name="MG90S", length=22.8, width=12.4, case=22.7, height=32.1, ear_z=18.5, ear_len=32.5,
            ear_t=2.5, shaft=5.8, holes=(28.0, 0.0), pilot=1.7, spline=4.8, mass=13.4,
            torque=1.8, horn_d=16.0, horn_t=2.0, horn_bolt_r=5.5)  # assumed: case, shaft, holes, horn
BRG_BIG = (35.0, 47.0, 7.0, 29.0)    # 6807: bore, outside, width, grams
BRG_PIVOT = (3.0, 10.0, 4.0, 1.5)    # 623

# --- our choices ---------------------------------------------------------------------------
CLR_POCKET = 0.3   # per side, around servo cases
CLR_RUN = 1.0      # gap between parts that turn past each other
CLR_RING = 0.3     # per side, printed guide ring of J4
WALL = 3.5
CHEEK = 6.0        # yoke cheek on the horn side
CAP = 6.0          # bolt-on cheek on the pivot side
L1 = 80.0          # J2 to J3
DRIVER = 4.5       # hole for an M2 head and its driver
PLA = 1.24e-3      # g/mm3
SOLID = 0.60       # printed mass / solid mass (4 walls, 25 % infill), an estimate


def cyl(d, z0, z1, x=0.0, y=0.0):
    return Pos(x, y, z0) * Cylinder(d / 2, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def ycyl(d, y0, y1, x=0.0, z=0.0):
    return Pos(x, y0, z) * Rot(-90, 0, 0) * Cylinder(d / 2, y1 - y0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def servo(s, grow=0.0):
    """Servo with its shaft on +Z, bottom of case at z=0, case reaching towards -X."""
    c = -s["shaft"]
    g = grow
    body = box(c - s["length"] / 2 - g, c + s["length"] / 2 + g, -s["width"] / 2 - g, s["width"] / 2 + g,
               -g, s["case"])
    ears = box(c - s["ear_len"] / 2 - g, c + s["ear_len"] / 2 + g, -s["width"] / 2 - g, s["width"] / 2 + g,
               s["ear_z"], s["ear_z"] + s["ear_t"])
    if grow:
        return body
    for x, y in ear_holes(s):
        ears -= cyl(2.2 if s is MINI else 3.2, s["ear_z"] - 1, s["ear_z"] + 5, x, y)
    return body + ears + cyl(s["spline"], s["case"], s["height"])


def ear_holes(s):
    hx, hy = s["holes"]
    return [(-s["shaft"] + i * hx / 2, j * hy / 2) for i in (-1, 1) for j in ((-1, 1) if hy else (0,))]


def horn(s, z_top):
    """Round horn, top face at z_top. Belongs to the part it turns."""
    return cyl(s["horn_d"], z_top - s["horn_t"], z_top)


# Places a +Z servo so its shaft points along +Y and its case hangs down, centred on the arm.
def lay(s, z):
    return Pos(0, -s["height"] / 2, z) * Rot(-90, 0, 0) * Rot(0, 0, -90)


def pitch_dims(s):
    """Y positions shared by both sides of a pitch joint, plus the radius the housing sweeps."""
    h = s["height"] / 2
    floor = 4.0 if s is BIG else 5.0
    half = s["width"] / 2 + CLR_POCKET + WALL
    top = s["ear_len"] / 2 - s["shaft"] + 1.5
    y_back = -h - floor
    return dict(y_back=y_back, y_ear=-h + s["ear_z"], y_horn=h, half=half, top=top,
                drop=s["ear_len"] / 2 + s["shaft"] + 1.5, cheek0=h - 1.0, cheek1=h - 1.0 + CHEEK,
                cap1=y_back - CLR_RUN, cap0=y_back - CLR_RUN - CAP,
                sweep=math.hypot(half, top) + CLR_RUN)


def pitch_housing(s, z, z_bottom):
    """Holds the servo of a pitch joint. Servo slides in from +Y, screws go through its ears."""
    d = pitch_dims(s)
    b = box(-d["half"], d["half"], d["y_back"], d["y_ear"], z_bottom, z + d["top"])
    b = fillet(b.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], 5)
    b -= lay(s, z) * servo(s, CLR_POCKET)
    for x, y in ear_holes(s):
        b -= lay(s, z) * cyl(s["pilot"], s["ear_z"] - 9, s["ear_z"] + 1, x, y)
    b -= ycyl(4.0, d["y_back"] - 1, d["y_back"] + (4.0 if s is BIG else 5.0) - 0.8, 0, z)     # M3 insert, pivot
    zc = z - s["shaft"] - s["length"] / 2                                                   # cable notch
    b -= box(-4, 4, -s["height"] / 2, d["y_ear"] + 1, zc - 2.2, zc + 3)
    return b


def horn_cheek(s, z, z_top):
    """Cheek bolted to the servo horn, reaching up to z_top."""
    d = pitch_dims(s)
    r = s["horn_d"] / 2 + 3.5
    c = ycyl(2 * r, d["cheek0"], d["cheek1"], 0, z) + box(-r, r, d["cheek0"], d["cheek1"], z, z_top)
    c -= ycyl(s["horn_d"] + 0.4, d["cheek0"] - 1, d["y_horn"], 0, z)
    c -= ycyl(6.5, d["cheek0"] - 1, d["cheek1"] + 1, 0, z)                                   # shaft screw
    for a in range(0, 360, 90):
        rr = s["horn_bolt_r"]
        c -= ycyl(2.2, d["cheek0"] - 1, d["cheek1"] + 1, rr * math.cos(math.radians(a)), z + rr * math.sin(math.radians(a)))
    return c


def cap_screws(s, z0, z1):
    half = pitch_dims(s)["half"]
    zc = (z0 + z1) / 2
    return [(-half + 5, zc), (half - 5, zc)]


def pivot_cap(s, z, z0, z1):
    """Bolt-on cheek for the far side: 623 bearing on an M3 screw. Lets the yoke go over the servo."""
    d = pitch_dims(s)
    p = ycyl(18, d["cap0"], d["cap1"], 0, z) + box(-d["half"], d["half"], d["cap0"], d["cap1"], z0, z1)
    p += box(-9, 9, d["cap0"], d["cap1"], z, z0 + 1)
    p -= ycyl(BRG_PIVOT[1] + 0.1, d["cap0"] - 1, d["cap0"] + BRG_PIVOT[2], 0, z)
    p -= ycyl(7.0, d["cap0"], d["cap1"] + 1, 0, z)
    for x, zz in cap_screws(s, z0, z1):
        p -= ycyl(3.4, d["cap0"] - 1, d["cap1"] + 1, x, zz)
    return p


def yoke_block(s, z0, z1, half=None):
    """Bridge between the two cheeks, with inserts for the pivot cap."""
    d = pitch_dims(s)
    half = half or d["half"]
    b = box(-half, half, d["cap1"], d["cheek1"], z0, z1)
    for x, zz in cap_screws(s, z0, z1):
        b -= ycyl(4.0, d["cap1"] - 1, d["cap1"] + 6, x, zz)
    return b


# --- skeleton: heights of the joint planes ---------------------------------------------------
B, M = pitch_dims(BIG), pitch_dims(MINI)
Z_SERVO1 = 7.5
Z_J1 = Z_SERVO1 + BIG["height"]                 # top of the base horn
Z_DECK = Z_J1 + 4.0                             # top of the base lid
Z_TABLE = Z_DECK + 0.8 + 5.0                    # top of the turntable disc
Z_J2 = round(Z_TABLE + B["drop"], 1)
Z_J3 = Z_J2 + L1
Z_SERVO4 = Z_J3 + B["sweep"] + 3.0
Z_J4 = Z_SERVO4 + MINI["height"]
Z_J5 = Z_J4 + 4.0 + M["drop"]
L2 = Z_J5 - Z_J3
Z_SERVO6 = Z_J5 + M["sweep"] + 3.0
Z_J6 = Z_SERVO6 + MINI["height"]
Z_G = Z_J6 + 17.0                               # gripper gear centres
G, CRANK, LINK_DX, LINK_DZ = 10.0, 32.0, 16.0, -4.0
Z_TCP = Z_G + CRANK + 25.0
Y = (0, 1, 0)
UP = (0, 0, 1)
#        name             point on axis    direction  range before checking (deg)
JOINTS = [("J1 base",     (0, 0, Z_J1), UP, (-90, 90)),
          ("J2 shoulder", (0, 0, Z_J2), Y, (-90, 90)),
          ("J3 elbow",    (0, 0, Z_J3), Y, (-90, 90)),
          ("J4 roll",     (0, 0, Z_J4), UP, (-90, 90)),
          ("J5 wrist",    (0, 0, Z_J5), Y, (-90, 90)),
          ("J6 tool",     (0, 0, Z_J6), UP, (-90, 90))]


# --- printed parts ---------------------------------------------------------------------------
def base():
    b = cyl(120, 0, 4) + cyl(104, 0, Z_J1 - 7)
    b -= cyl(97, 3, Z_J1)
    for x, y in ear_holes(BIG):                                   # posts under the servo ears
        px = x + math.copysign(1.5, x + BIG["shaft"])
        b += cyl(9, 2, Z_SERVO1 + BIG["ear_z"], px, y)
    b -= Pos(0, 0, Z_SERVO1) * servo(BIG, CLR_POCKET)
    for x, y in ear_holes(BIG):
        b -= cyl(BIG["pilot"], Z_SERVO1 + BIG["ear_z"] - 12, 60, x, y)
    for a in range(45, 360, 90):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        b += cyl(9, 2, Z_J1 - 7, 45 * c, 45 * s)
        b -= cyl(4.0, Z_J1 - 14, 60, 45 * c, 45 * s)              # lid inserts
        b -= cyl(4.4, -1, 5, 56 * c, 56 * s)                      # table screws
    return b - box(-60, -40, -6, 6, 5, 17)                        # cable opening


def base_lid():
    z0 = Z_J1 - 7
    b = cyl(104, z0, Z_J1 - 4) + cyl(58, z0, Z_DECK)
    b -= cyl(42, z0 - 1, 60)
    b -= cyl(BRG_BIG[1] + 0.1, Z_DECK - BRG_BIG[2], 60)
    b -= Pos(0, 0, Z_SERVO1) * servo(BIG, CLR_POCKET)
    for a in range(45, 360, 90):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        b -= cyl(3.4, 0, 60, 45 * c, 45 * s)
    return b


def horn_screw_xy(s):
    r = s["horn_bolt_r"] * math.sqrt(0.5)
    return [(i * r, j * r) for i in (-1, 1) for j in (-1, 1)]


def horn_screws(s, z0, z_head, z1):
    """Shaft screw and four horn screws, widened above z_head so heads and driver can get in."""
    out = cyl(6.5, z0, z1)
    for x, y in horn_screw_xy(s):
        out += cyl(2.2, z0, z1, x, y) + cyl(DRIVER, z_head, z1, x, y)
    return out


def turntable():
    disc = Z_DECK + 0.8
    t = cyl(64, disc, Z_TABLE) + cyl(39, Z_DECK, disc)
    t += cyl(BRG_BIG[0] - 0.1, Z_DECK - BRG_BIG[2], Z_DECK + 0.1)
    t -= cyl(BIG["horn_d"] + 0.4, 0, Z_J1)
    t += pitch_housing(BIG, Z_J2, Z_TABLE - 0.5)
    # The horn screws are reached through the empty servo pocket above
    return t - horn_screws(BIG, Z_J1 - 1, Z_J1 + 4, Z_J2 - 30)


def upper_arm():
    z0, z1 = Z_J2 + B["sweep"], Z_J3 - B["drop"]
    a = yoke_block(BIG, z0, z1) + horn_cheek(BIG, Z_J2, z0 + 1) + pitch_housing(BIG, Z_J3, z1 - 0.5)
    return a - Pos(0, 0, (z0 + z1) / 2 + 1) * Rot(0, 90, 0) * Cylinder(4, 60)   # cable tunnel


RING_OD, RING_BORE, RING_DEPTH = 54.0, 48.0, 7.0


def forearm_lower():
    z0 = Z_J3 + B["sweep"]
    f = cyl(RING_OD, z0, Z_J4 - 0.5)
    f -= box(-40, 40, -40, B["cap1"], z0 - 1, z0 + 14.5)                          # flat for the pivot cap
    f += yoke_block(BIG, z0, z0 + 14) + horn_cheek(BIG, Z_J3, z0 + 1)
    f -= cyl(RING_BORE, Z_J4 - RING_DEPTH - 1.0, Z_J4)                            # guide ring of J4
    # servo drops in from above: case pocket, slot for the ears, screw holes, cable exit
    f -= Pos(0, 0, Z_SERVO4) * servo(MINI, CLR_POCKET)
    ear, c = Z_SERVO4 + MINI["ear_z"], -MINI["shaft"]
    e, w = MINI["ear_len"] / 2 + 0.4, MINI["width"] / 2 + CLR_POCKET
    f -= box(c - e, c + e, -w, w, ear, Z_J4)
    for x, y in ear_holes(MINI):
        f -= cyl(MINI["pilot"], ear - 9, ear + 1, x, y)
    end = c - MINI["length"] / 2
    f -= box(end - 20, end + 1, -4, 4, Z_SERVO4, Z_SERVO4 + 7)
    for side in (-1, 1):                                                          # weight relief
        f -= box(-14, 9, side * 16 - 4.5, side * 16 + 4.5, z0 + 15, Z_J4)
    return f


def forearm_upper():
    u = cyl(RING_OD, Z_J4 + 0.5, Z_J4 + 4) + cyl(RING_BORE - 2 * CLR_RING, Z_J4 - RING_DEPTH, Z_J4 + 1)
    u -= cyl(RING_BORE - 2 * CLR_RING - 6, 0, Z_J4)
    u += cyl(MINI["horn_d"] + 6, Z_J4 - 1.0, Z_J4 + 0.6)
    u -= cyl(MINI["horn_d"] + 0.4, 0, Z_J4)
    u += pitch_housing(MINI, Z_J5, Z_J4 + 3.5)
    return u - horn_screws(MINI, Z_J4 - 2, Z_J4 + 3, Z_J5 - 16)


def wrist():
    z0 = Z_J5 + M["sweep"]
    w = yoke_block(MINI, z0, z0 + 11) + horn_cheek(MINI, Z_J5, z0 + 1)
    zt = Z_SERVO6 + MINI["ear_z"]
    ec = -MINI["shaft"]
    w += box(ec - 18, ec + 18, -M["half"], M["half"], z0, zt)
    w -= Pos(0, 0, Z_SERVO6) * servo(MINI, CLR_POCKET)
    for x, y in ear_holes(MINI):
        w -= cyl(MINI["pilot"], zt - 9, zt + 1, x, y)
    cx = ec - MINI["length"] / 2
    return w - box(cx - 9, cx + 1, -4, 4, Z_SERVO6, Z_SERVO6 + 7)


# --- gripper: two meshing gears, each with a crank and a parallel link --------------------------
GEAR_M, GEAR_Z = 1.0, 20
YG0, YG1 = 0.6, 5.6         # gear and link layer
YF0, YF1 = 6.1, 11.1        # finger layer
GRIP_HORN_D = 12.0          # horn cut down to fit inside the gear root
PLATE_BACK = YG0 + 2.0 - MINI["height"] + MINI["ear_z"] + MINI["ear_t"]   # puts the horn 2 mm into the gear
PLATE_FRONT = -3.0


def gear_profile(phase_deg, backlash=0.15):
    """Involute spur gear outline, 20 degree pressure angle."""
    r, pa = GEAR_M * GEAR_Z / 2, math.radians(20)
    rb, ra, rf = r * math.cos(pa), r + GEAR_M, r - 1.25 * GEAR_M
    inv = lambda a: math.tan(a) - a
    half = math.pi / (2 * GEAR_Z) - backlash / (2 * r)
    flank = []
    for i in range(7):
        q = max(rb, rf) + (ra - max(rb, rf)) * i / 6
        flank.append((q, half + inv(pa) - inv(math.acos(min(1, rb / q)))))
    pts = []
    for k in range(GEAR_Z):
        c = math.radians(phase_deg) + 2 * math.pi * k / GEAR_Z
        side = [(rf, -half - inv(pa))] + [(q, -h) for q, h in flank] + [(q, h) for q, h in reversed(flank)] + [(rf, half + inv(pa))]
        pts += [(q * math.cos(c + h), q * math.sin(c + h)) for q, h in side]
    return pts


def bar(x0, z0, x1, z1, w, y0, y1):
    a = math.degrees(math.atan2(x1 - x0, z1 - z0))
    n = math.hypot(x1 - x0, z1 - z0)
    b = ycyl(w, y0, y1) + ycyl(w, y0, y1, 0, n) + box(-w / 2, w / 2, y0, y1, 0, n)
    return Pos(x0, 0, z0) * Rot(0, a, 0) * b


def crank(side):
    pts = gear_profile(0 if side < 0 else 180 / GEAR_Z)
    face = make_face(Plane.XZ * Polyline(*pts, close=True))
    g = Pos(side * G, YG1, Z_G) * extrude(face, YG1 - YG0)        # Plane.XZ points to -Y
    g += bar(side * G, Z_G, side * G, Z_G + CRANK, 8, YG0, YG1)
    if side < 0:                                                  # driven by the servo horn
        g -= ycyl(GRIP_HORN_D + 0.4, YG0 - 1, YG0 + 2.0, side * G, Z_G)
        g -= ycyl(5.0, YG0 - 1, YG1 + 1, side * G, Z_G)
    else:
        g -= ycyl(3.3, YG0 - 1, YG1 + 1, side * G, Z_G)
    return g - ycyl(2.6, YG0 - 1, YG1 + 1, side * G, Z_G + CRANK)


def link(side):
    x, z = side * (G + LINK_DX), Z_G + LINK_DZ
    b = bar(x, z, x, z + CRANK, 7, YG0, YG1)
    return b - ycyl(3.3, YG0 - 1, YG1 + 1, x, z) - ycyl(2.6, YG0 - 1, YG1 + 1, x, z + CRANK)


def finger(side):
    zt = Z_G + CRANK
    f = bar(side * G, zt, side * (G + LINK_DX), zt + LINK_DZ, 9, YF0, YF1)
    f += bar(side * G, zt, side * 7, zt + 40, 9, YF0, YF1)
    a, b = sorted((side * 0.25, side * 4.0))
    f += box(a, b, -8, YF1, zt + 8, zt + 42)
    f += box(*sorted((side * 0.25, side * 9.0)), YF0, YF1, zt + 8, zt + 42)
    return f - ycyl(2.6, YF0 - 1, YF1 + 1, side * G, zt) - ycyl(2.6, YF0 - 1, YF1 + 1, side * (G + LINK_DX), zt + LINK_DZ)


def gripper_servo_at():
    y0 = PLATE_BACK - (MINI["ear_z"] + MINI["ear_t"])             # ears against the back of the plate
    return Pos(-G, y0, Z_G) * Rot(-90, 0, 0) * Rot(0, 0, 90)


def gripper_base():
    z0, z1 = Z_J6 - 0.0, Z_G + 24
    p = box(-31, 31, PLATE_BACK, PLATE_FRONT, z0, Z_G + 5) + box(-22, 15, PLATE_BACK, PLATE_FRONT, z0, z1)
    p += cyl(24, z0, z0 + 4) + box(-12, 12, -6, 6, z0, z0 + 3.5)
    p -= box(-31, 31, YG0 - 0.6, 20, z0 + 4, z1)                  # keep the gear layer free
    p -= horn_screws(MINI, z0 - 1, z0 + 3, z0 + 5)
    p -= gripper_servo_at() * servo(MINI, CLR_POCKET)
    p -= ycyl(GRIP_HORN_D + 2, PLATE_BACK, 1, -G, Z_G)
    for x, y in ear_holes(MINI):
        p -= gripper_servo_at() * cyl(1.7, 15, 40, x, y)
    for x, z in ((G, Z_G), (G + LINK_DX, Z_G + LINK_DZ), (-G - LINK_DX, Z_G + LINK_DZ)):
        p += ycyl(6.5, PLATE_FRONT - 0.1, YG0 - 0.3, x, z)
        p -= ycyl(2.5, PLATE_BACK - 1, 3, x, z)
    return p


def brg(spec, z0):
    return cyl(spec[1], z0, z0 + spec[2]) - cyl(spec[0], z0, z0 + spec[2])


def pivot_bearing(s, z):
    d = pitch_dims(s)
    return ycyl(10, d["cap0"], d["cap0"] + 4, 0, z) - ycyl(3, d["cap0"], d["cap0"] + 4, 0, z)


def yhorn(s, z):
    return ycyl(s["horn_d"], s["height"] / 2 - s["horn_t"], s["height"] / 2, 0, z)


def build():
    """Return {link number: [(name, solid, kind, grams or None)]}. Link 0 is fixed; link n turns with Jn."""
    up = lambda s, z: Pos(0, 0, z) * servo(s)
    zb, zf, zw = Z_J2 + B["sweep"], Z_J3 + B["sweep"], Z_J5 + M["sweep"]
    P, S, H, R = "printed", "servo", "horn", "bearing"
    return {
        0: [("base", base(), P, None), ("base_lid", base_lid(), P, None), ("servo_J1", up(BIG, Z_SERVO1), S, BIG["mass"]),
            ("bearing_J1", brg(BRG_BIG, Z_DECK - BRG_BIG[2]), R, BRG_BIG[3])],
        1: [("turntable", turntable(), P, None), ("horn_J1", horn(BIG, Z_J1), H, 2.0),
            ("servo_J2", lay(BIG, Z_J2) * servo(BIG), S, BIG["mass"])],
        2: [("upper_arm", upper_arm(), P, None), ("cap_J2", pivot_cap(BIG, Z_J2, zb, Z_J3 - B["drop"]), P, None),
            ("horn_J2", yhorn(BIG, Z_J2), H, 2.0), ("bearing_J2", pivot_bearing(BIG, Z_J2), R, BRG_PIVOT[3]),
            ("servo_J3", lay(BIG, Z_J3) * servo(BIG), S, BIG["mass"])],
        3: [("forearm_lower", forearm_lower(), P, None), ("cap_J3", pivot_cap(BIG, Z_J3, zf, zf + 14), P, None),
            ("horn_J3", yhorn(BIG, Z_J3), H, 2.0), ("bearing_J3", pivot_bearing(BIG, Z_J3), R, BRG_PIVOT[3]),
            ("servo_J4", up(MINI, Z_SERVO4), S, MINI["mass"])],
        4: [("forearm_upper", forearm_upper(), P, None), ("horn_J4", horn(MINI, Z_J4), H, 0.5),
            ("servo_J5", lay(MINI, Z_J5) * servo(MINI), S, MINI["mass"])],
        5: [("wrist", wrist(), P, None), ("cap_J5", pivot_cap(MINI, Z_J5, zw, zw + 11), P, None),
            ("horn_J5", yhorn(MINI, Z_J5), H, 0.5), ("bearing_J5", pivot_bearing(MINI, Z_J5), R, BRG_PIVOT[3]),
            ("servo_J6", up(MINI, Z_SERVO6), S, MINI["mass"])],
        6: [("gripper_base", gripper_base(), P, None), ("horn_J6", horn(MINI, Z_J6), H, 0.5),
            ("servo_grip", gripper_servo_at() * servo(MINI), S, MINI["mass"]),
            ("horn_grip", ycyl(GRIP_HORN_D, YG0, YG0 + 2, -G, Z_G), H, 0.4),
            ("crank_left", crank(-1), P, None), ("crank_right", crank(1), P, None),
            ("link_left", link(-1), P, None), ("link_right", link(1), P, None),
            ("finger_left", finger(-1), P, None), ("finger_right", finger(1), P, None)],
    }


def grams(solid, kind, mass):
    return solid.volume * PLA * SOLID if mass is None else mass


if __name__ == "__main__":
    print(f"J1 {Z_J1:.1f}  J2 {Z_J2:.1f}  J3 {Z_J3:.1f}  J4 {Z_J4:.1f}  J5 {Z_J5:.1f}  J6 {Z_J6:.1f}  TCP {Z_TCP:.1f}")
    print(f"J2-J3 {L1:.1f}  J3-J5 {L2:.1f}  J5-TCP {Z_TCP - Z_J5:.1f}")
    for n, parts in build().items():
        for name, s, kind, m in parts:
            bb = s.bounding_box()
            print(f"{n} {name:14s} solids {len(s.solids())} valid {s.is_valid} {grams(s, kind, m):6.1f} g  z {bb.min.Z:6.1f}..{bb.max.Z:6.1f}")
