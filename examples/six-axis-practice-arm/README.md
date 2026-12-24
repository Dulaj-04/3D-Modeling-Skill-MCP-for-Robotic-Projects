# Practice six-axis arm

A study model, designed from scratch to learn six-axis arm design. **Do not print it.** Servo sizes are
Tower Pro catalogue values; case depth, shaft offset, ear holes and horns are assumed, not measured.

- `six_axis_arm.py`: the model (build123d). All sizes are named at the top.
- `check_arm.py`: `overlap`, `insert`, `assemble`, `sweep`, `grip`, `load`, `kinematics`
- `render_arm.py OUTDIR`, `export_arm.py OUTDIR`
- `six_axis_practice_arm.step`, `stl/` (17 printed parts, in assembly position, not print position)

Needs: `pip install build123d trimesh python-fcl pyvista`, and OSMesa or EGL for the pictures.

| Between | mm |
|---|---|
| Table to J2 shoulder | 98.9 |
| J2 to J3 | 80.0 |
| J3 to J5 (J4 lies between them) | 86.4 |
| J5 to fingertip grip point | 125.7 |

Not done: cable routing, screws as solids, print directions, strength, a printed test.
The gripper hangs on the J6 servo shaft alone. All masses are estimates.
