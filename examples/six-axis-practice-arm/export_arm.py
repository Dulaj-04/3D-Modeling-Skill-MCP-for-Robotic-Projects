"""Write the assembly (STEP) and every printed part (STL). Usage: export_arm.py OUTDIR"""
import sys, pathlib
from build123d import Color, Compound, export_step, export_stl
import six_axis_arm as A
out = pathlib.Path(sys.argv[1]); (out / "stl").mkdir(parents=True, exist_ok=True)
groups = []
for n, parts in A.build().items():
    kids = []
    for name, s, kind, _ in parts:
        s.label = name; s.color = Color(0.17, 0.18, 0.22) if kind == "servo" else Color(0.85, 0.47, 0.23) if n % 2 else Color(0.31, 0.56, 0.75)
        kids.append(s)
        if kind == "printed": export_stl(s, str(out / "stl" / f"{name}.stl"), tolerance=0.05)
    groups.append(Compound(label=f"link_{n}", children=kids))
export_step(Compound(label="six_axis_practice_arm", children=groups), str(out / "six_axis_practice_arm.step"))
