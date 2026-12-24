"""Measure a CAD file and set it beside the studied designs."""

from __future__ import annotations

import math
from collections import Counter
from pathlib import Path

from . import library

MESH = {".stl", ".obj", ".3mf", ".ply"}
STEP = {".step", ".stp"}
MAX_BYTES = 200 * 1024 * 1024
MAX_BODIES = 40
SAMPLES = 1200


def _need(extra: str):
    return RuntimeError(f"Measuring this file needs extra packages. Install with: "
                        f"pip install 'robot-design-mcp[{extra}]'")


def _wall(mesh):
    """Thickness in mm at sampled points: straight in from the surface to the opposite wall."""
    import numpy as np
    import trimesh

    points, faces = trimesh.sample.sample_surface(mesh, SAMPLES, seed=0)
    normals = mesh.face_normals[faces]
    hits, rays, tris = mesh.ray.intersects_location(points - normals * 1e-3, -normals, multiple_hits=False)
    if not len(hits):
        return None
    facing = np.einsum("ij,ij->i", mesh.face_normals[tris], -normals[rays]) > 0.9
    d = np.linalg.norm(hits[facing] - points[rays[facing]], axis=1)
    return d if len(d) >= 50 else None


def _mesh_holes(mesh) -> Counter:
    """Round openings in flat faces. A hole right through a plate has two."""
    import numpy as np

    found: Counter = Counter()
    if len(mesh.faces) > 300_000:
        return found
    for i in np.argsort(-mesh.facets_area)[:200]:
        near: dict[int, list[int]] = {}
        for a, b in mesh.facets_boundary[i]:
            near.setdefault(int(a), []).append(int(b))
            near.setdefault(int(b), []).append(int(a))
        centres = mesh.triangles_center[mesh.facets[i]]
        seen: set[int] = set()
        for start in near:
            if start in seen:
                continue
            loop, todo = [], [start]
            seen.add(start)
            while todo:
                v = todo.pop()
                loop.append(v)
                for w in near[v]:
                    if w not in seen:
                        seen.add(w)
                        todo.append(w)
            if len(loop) < 10 or any(len(near[v]) != 2 for v in loop):
                continue
            p = mesh.vertices[loop]
            c = p.mean(axis=0)
            r = np.linalg.norm(p - c, axis=1)
            away = np.linalg.norm(centres - c, axis=1)
            # The flat face lies outside the circle of an opening, and inside the circle of an outer edge.
            if r.std() < 0.02 * r.mean() and away.min() > 0.85 * r.mean() and away.max() > r.mean():
                found[round(2 * float(r.mean()), 1)] += 1
    return found


def _read_mesh(path: Path):
    try:
        import trimesh
    except ImportError as e:
        raise _need("mesh") from e
    mesh = trimesh.load(path, force="mesh")
    if not len(mesh.faces):
        raise ValueError(f"{path.name} holds no surface.")
    return [(b, abs(float(b.volume)), _mesh_holes(b)) for b in mesh.split(only_watertight=False)] or \
        [(mesh, abs(float(mesh.volume)), _mesh_holes(mesh))]


def _read_step(path: Path):
    try:
        import numpy as np
        import trimesh
        from OCP.BRep import BRep_Tool
        from OCP.BRepAdaptor import BRepAdaptor_Surface
        from OCP.BRepGProp import BRepGProp
        from OCP.BRepMesh import BRepMesh_IncrementalMesh
        from OCP.GeomAbs import GeomAbs_Cylinder
        from OCP.GProp import GProp_GProps
        from OCP.IFSelect import IFSelect_RetDone
        from OCP.STEPControl import STEPControl_Reader
        from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED, TopAbs_SOLID
        from OCP.TopExp import TopExp_Explorer
        from OCP.TopLoc import TopLoc_Location
        from OCP.TopoDS import TopoDS
    except ImportError as e:
        raise _need("step") from e

    face_of = getattr(TopoDS, "Face_s", None) or TopoDS.Face

    def each(shape, kind):
        ex = TopExp_Explorer(shape, kind)
        while ex.More():
            yield ex.Current()
            ex.Next()

    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone:
        raise ValueError(f"{path.name} could not be read as STEP.")
    reader.TransferRoots()
    out = []
    for solid in each(reader.OneShape(), TopAbs_SOLID):
        props = GProp_GProps()
        BRepGProp.VolumeProperties_s(solid, props)
        BRepMesh_IncrementalMesh(solid, 0.1, False, 0.3, False)
        verts, tris, turns = [], [], Counter()
        for f in each(solid, TopAbs_FACE):
            f = face_of(f)
            back = f.Orientation() == TopAbs_REVERSED
            surf = BRepAdaptor_Surface(f)
            if surf.GetType() == GeomAbs_Cylinder and back == surf.Cylinder().Position().Direct():
                turns[round(2 * surf.Cylinder().Radius(), 2)] += \
                    (surf.LastUParameter() - surf.FirstUParameter()) / (2 * math.pi)
            loc = TopLoc_Location()
            t = BRep_Tool.Triangulation_s(f, loc)
            if t is None:
                continue
            base, move = len(verts), loc.Transformation()
            for i in range(1, t.NbNodes() + 1):
                p = t.Node(i).Transformed(move)
                verts.append((p.X(), p.Y(), p.Z()))
            for i in range(1, t.NbTriangles() + 1):
                tri = [t.Triangle(i).Value(k) - 1 + base for k in (1, 2, 3)]
                tris.append(tri[::-1] if back else tri)
        # Inner faces that go all the way round are holes; part-turns are inside corners.
        holes = Counter({d: round(n) for d, n in turns.items() if n > 0.9})
        out.append((trimesh.Trimesh(np.array(verts), np.array(tris)), abs(props.Mass()), holes))
    if not out:
        raise ValueError(f"{path.name} holds no solid body, only surfaces or sketches.")
    return out


def study(file: str) -> dict:
    path = Path(file).expanduser()
    kind = path.suffix.lower()
    if kind not in MESH | STEP:
        raise ValueError(f"Cannot measure '{path.name}'. Use STEP, STL, 3MF, OBJ or PLY. Export other formats first.")
    if not path.is_file():
        raise ValueError(f"No file at {path}. The server reads files on the computer it runs on.")
    if path.stat().st_size > MAX_BYTES:
        raise ValueError(f"{path.name} is over 200 MB. Export one part at a time.")
    bodies = _read_step(path) if kind in STEP else _read_mesh(path)
    bodies.sort(key=lambda b: -b[1])

    import numpy as np

    out, walls, holes = [], [], Counter()
    for mesh, volume, h in bodies[:MAX_BODIES]:
        w = _wall(mesh)
        holes.update(h)
        if w is not None:
            walls.append((volume, float(np.median(w))))
        out.append(dict(size_mm=[round(float(x), 1) for x in mesh.extents], volume_cm3=round(volume / 1000, 2),
                        closed=bool(mesh.is_watertight),
                        wall_mm=dict(zip(("thin_tenth", "typical"),
                                         (round(float(x), 2) for x in np.percentile(w, [10, 50]))))
                        if w is not None else None))
    lo = np.min([m.bounds[0] for m, _, _ in bodies], axis=0)
    hi = np.max([m.bounds[1] for m, _, _ in bodies], axis=0)
    result = dict(
        file=path.name, bodies=len(bodies), bodies_measured=len(out),
        overall_mm=[round(float(x), 1) for x in hi - lo],
        volume_cm3=round(sum(v for _, v, _ in bodies) / 1000, 2),
        holes_mm=[dict(diameter=d, count=n) for d, n in holes.most_common(12)],
        holes_are="holes in the solid, by their round inner faces" if kind in STEP else
                  "round openings in flat faces, so a hole right through counts twice",
        parts=out, compared=[], not_checked=["strength", "overhangs", "whether it fits your real components"],
    )
    q = library.stats()["walls"]
    if walls:
        t = sorted(w for _, w in walls)[len(walls) // 2]
        low, mid, high = q["quartiles_mm"]
        place = "below" if t < low else "above" if t > high else "inside"
        result["compared"].append(f"Typical wall {t:.1f} mm, {place} the middle half of {q['designs']} studied designs "
                                  f"({low:g}-{high:g} mm, typical {mid:g}).")
    if any(not b["closed"] for b in out):
        result["compared"].append("At least one body is not a closed surface, so its volume and walls may be wrong.")
    if hi.max() - lo.min() and max(result["overall_mm"]) < 3:
        result["compared"].append("The whole file is under 3 mm. It is probably saved in metres or inches.")
    return result
