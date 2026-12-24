"""Pictures of the practice arm. Usage: render_arm.py OUTDIR"""
import sys
import numpy as np, pyvista as pv, trimesh
import check_arm as C, six_axis_arm as A

out = sys.argv[1]
COL = {"servo": "#2b2f38", "horn": "#e8e8e8", "bearing": "#b8bcc4"}
LINK = ["#5b6b7f", "#d9793b", "#4f8fc0", "#d9793b", "#4f8fc0", "#d9793b", "#7a9a4a"]
MESH = []
for n, name, s, kind, _ in C.PARTS:
    V, T = s.tessellate(0.1, 0.25)
    m = trimesh.Trimesh([tuple(v) for v in V], T)
    MESH.append((n, name, kind, m))


def draw(pl, q, shift=None, opacity=1.0):
    T = C.chain(q)
    for n, name, kind, m in MESH:
        v = trimesh.transform_points(m.vertices, T[n]) + (shift(n, name) if shift else 0)
        poly = pv.PolyData(v, np.c_[np.full(len(m.faces), 3), m.faces])
        pl.add_mesh(poly, color=COL.get(kind, LINK[n]), smooth_shading=True, split_sharp_edges=True, feature_angle=30,
                    ambient=.25, specular=.15, opacity=opacity)


def shot(file, q, cam, focus, scale, size=(900, 1100), shift=None):
    pl = pv.Plotter(off_screen=True, window_size=size, lighting="three lights")
    pl.set_background("white"); draw(pl, q, shift)
    pl.camera.parallel_projection = True
    pl.camera.focal_point = focus; pl.camera.position = np.array(focus) + 1000 * np.array(cam) / np.linalg.norm(cam)
    pl.camera.up = (0, 0, 1); pl.camera.parallel_scale = scale
    pl.enable_anti_aliasing("ssaa"); pl.screenshot(f"{out}/{file}.png"); pl.close()


def apart(n, name):
    d = np.array([0., 0., n * 38.])
    if name.startswith("cap") or name.startswith("bearing_J") and n > 1: d[1] -= 45 + 18 * name.startswith("bearing")
    if name in ("servo_J2", "servo_J3", "servo_J5"): d[1] += 60
    if name.startswith("horn_J") and n in (2, 3, 5): d[1] += 85
    if name in ("base_lid", "bearing_J1"): d[2] += 18 if name == "base_lid" else 28
    return d


shot("home", [0] * 6, (1, -1.3, .45), (0, 0, 205), 225)
shot("side", [0] * 6, (1, 0, 0), (0, 0, 205), 225)
shot("reaching", [25, 35, 75, 0, 60, 0], (.6, -1.4, .5), (60, 25, 125), 170, (1200, 900))
shot("exploded", [0] * 6, (1, .55, .3), (0, 0, 320), 360, (1000, 1300), apart)
