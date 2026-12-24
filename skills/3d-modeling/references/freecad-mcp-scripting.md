# FreeCAD via the MCP tools - scripting reference

**Status of the snippets:** the API calls below are standard FreeCAD Python (Part, Mesh, MeshPart, Import). They were written from the FreeCAD API documentation and community FreeCAD scripting guides, *not run* in the session that created this skill, because the FreeCAD connection was unreachable then. Run the first snippet in every new session as a smoke test and fix any API drift (FreeCAD 0.21 vs 1.x) before building on it.

## Contents
1. How the tools behave
2. Smoke test and failure handling
3. Parameter block and part functions
4. Booleans, placement, primitives, profiles
5. Verification snippets (bbox, mass, interference, sweep)
6. Export and getting files back to the user
7. Fallback: CadQuery in the sandbox
8. Robust modelling notes, servo dummy and pocket helper
9. Pitfalls
10. Lessons from modelling a servo arm: pose-driven assemblies, Location vs geometry, macros, audits, tool behaviour, planar prototype

## 1. How the tools behave

| Tool | Use for | Notes |
|---|---|---|
| `mcp__freecad__execute_code` | Normal modelling on the live GUI | Runs on FreeCAD's GUI thread; default 90 s budget (raise with `timeout`, cap 1800). Returns printed output and, by default, a screenshot. Set `include_screenshot=false` for pure analysis to save tokens. `view_name` picks the camera (Isometric, Front, Top, Right, ...) |
| `mcp__freecad__create_document` | New document | Name it after the project |
| `mcp__freecad__create_object` | One-off primitives (`Part::Box`, `Part::Cylinder`, `Part::Cut`, `PartDesign::Body`) | Fine for quick tests; scripts are better for parametric parts |
| `mcp__freecad__execute_code_async` | Very heavy boolean/loft work | Background thread: must not touch the document directly. Do the maths in the thread, then apply results through the injected `commit(fn)` helper |
| `mcp__freecad__execute_code_headless` | Risky OCCT operations (threads, big lofts) | Needs `freecadcmd` on the MCP server machine; it is not always installed |
| `mcp__freecad__get_rpc_status` | Is the connection healthy? | Works even when the GUI thread is stuck |

Important: **files written by FreeCAD land on the user's computer**, not in the chat sandbox. Tell the user the exact folder, or use the CadQuery fallback when files must be delivered inside the conversation.

## 2. Smoke test and failure handling

```python
import FreeCAD as App
print("FreeCAD", App.Version()[:3])
import Part, Mesh, MeshPart
print("open docs:", list(App.listDocuments().keys()))
print("box volume:", Part.makeBox(10, 10, 10).Volume)   # expect 1000.0
```

If the call errors: try `get_rpc_status`; if that also errors, the add-on/RPC server is not running. Tell the user to open FreeCAD and start the MCP add-on's RPC server, then retry. If the headless tool reports `freecadcmd not found`, do not keep retrying. Use the CadQuery fallback (section 7) and say which tool produced the files.

## 3. Parameter block and part functions

```python
import FreeCAD as App, Part
from FreeCAD import Vector as V

# ---------- PARAMETERS (mm, degrees) ----------
BOX_W        = 40.0
CLR_SLIDE    = 0.35      # per side, sliding fit - update after the test coupon
CLR_PIN      = 0.20
WALL         = 1.2
PARTS = {   # measured with calipers, note radius vs diameter!
    "servo_body": (22.5, 12.0, 28.0),   # L, W, H excluding horn (example - MEASURE)
}

def box(l, w, h, x=0, y=0, z=0):
    return Part.makeBox(l, w, h, V(x, y, z))

def cyl(r, h, x=0, y=0, z=0, axis=(0, 0, 1)):
    return Part.makeCylinder(r, h, V(x, y, z), V(*axis))

def make_jaw():
    j = box(45, 8, 22)
    j = j.cut(cyl(1.7 + CLR_PIN, 30, 10, -1, 11, axis=(0, 1, 0)))   # pivot hole example
    return j

def show(doc, shape, name, color=None):
    o = doc.addObject("Part::Feature", name)
    o.Shape = shape
    if color and o.ViewObject:
        o.ViewObject.ShapeColor = color
    return o

doc = App.ActiveDocument or App.newDocument("Project")
show(doc, make_jaw(), "Jaw")
doc.recompute()
```

Rules that keep scripts maintainable: one function per part returning a `Part.Shape`, no magic numbers inside functions, dummy solids for bought hardware kept next to the real parts, assembly done by `shape.copy()` then `translate`/`rotate`.

## 4. Booleans, placement, primitives, profiles

```python
a = box(20, 10, 5)
b = cyl(2, 10, 10, 5, -2)
cut  = a.cut(b)                 # subtract
fuse = a.fuse(b).removeSplitter()   # union, then merge coplanar faces
both = a.common(b)              # intersection (used for interference)

s = a.copy()
s.translate(V(10, 0, 0))                       # in place
s.rotate(V(0, 0, 0), V(0, 0, 1), 30)           # centre, axis, degrees; in place

# Extruded 2D profile (e.g. a lightened link)
pts = [V(0,0,0), V(70,0,0), V(70,8,0), V(0,8,0), V(0,0,0)]
face = Part.Face(Part.makePolygon(pts))
link = face.extrude(V(0, 0, 3))                # thickness 3 mm

# Fillet edges
link = link.makeFillet(1.0, link.Edges)         # may fail on complex shapes; select edges instead
```

Gears: for involute teeth use the FreeCAD Gear workbench (FCGear add-on) or generate racks with straight (trapezoid) teeth for a small printed rack; the tooth profile of a printed micro rack is limited by print resolution anyway. A rack of module m has tooth pitch pi x m.

## 5. Verification snippets

```python
def bbox(shape):
    b = shape.BoundBox
    return (b.XLength, b.YLength, b.ZLength)

def mass_g(shape, density=1.24, fill=0.6):      # PLA, small part, 3 perimeters + 10-15% infill (estimate)
    return shape.Volume / 1000.0 * density * fill

def interference(a, b, tol=0.5):                # mm^3
    v = a.common(b).Volume
    return v if v > tol else 0.0

def check_envelope(shapes, max_l, max_w):
    comp = Part.makeCompound(shapes)
    b = comp.BoundBox
    return b.XLength <= max_l and b.YLength <= max_w, (b.XLength, b.YLength, b.ZLength)

# Range-of-motion sweep of a lift joint (pivot at origin, axis Y)
import math
def pose(shape, angle, pivot=V(0, 0, 0), axis=V(0, 1, 0)):
    s = shape.copy()
    s.rotate(pivot, axis, angle)
    return s

for ang in range(0, 61, 5):
    moved = pose(make_jaw(), ang)
    print(ang, interference(moved, box(200, 200, 2, -50, -100, -2)))   # e.g. against the floor plane
```

Also run `shape.isValid()` and `shape.check()` on every part before export, and `shape.ShapeType == 'Solid'` (fuses can produce compounds).

## 6. Export and getting files back to the user

```python
import Part, Mesh, MeshPart, os
out = os.path.expanduser("~/Documents/robot_arm")     # on the USER'S machine
os.makedirs(out, exist_ok=True)

objs = [o for o in doc.Objects if o.isDerivedFrom("Part::Feature")]
Part.export(objs, os.path.join(out, "arm_assembly.step"))          # STEP

for o in objs:                                                     # one STL per part, print orientation
    m = MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.05, AngularDeflection=0.3)
    m.write(os.path.join(out, o.Label + ".stl"))

doc.saveAs(os.path.join(out, "arm.FCStd"))
print("saved to", out)
```

STL deflection 0.05 mm keeps small holes round; 0.1 mm is enough for large parts. Report the folder to the user; if the conversation needs the files, regenerate with CadQuery in the sandbox.

## 7. Fallback: CadQuery in the sandbox

```bash
pip install cadquery --break-system-packages   # pulls OCP wheels from PyPI
```
```python
import cadquery as cq
jaw = (cq.Workplane("XY").box(45, 8, 22, centered=False)
       .faces(">Z").workplane().hole(3.4))
cq.exporters.export(jaw, "jaw.step")
cq.exporters.export(jaw, "jaw.stl")
```
Check that `pip` can reach the wheels (network allow-list) and tell the user if it cannot. OpenSCAD is the other option (`apt` via the Ubuntu mirror), good for simple parametric solids.

## 8. Robust modelling notes (GUI edits and scripts)

- FreeCAD 1.0 reportedly added topological-naming mitigation and an integrated Assembly workbench, but a community modeller still advises building on **datum planes/axes driven by parameters** rather than referencing faces and edges. Check the version printed by the smoke test and behave accordingly.
- For models a human will edit later, keep parameters in a Spreadsheet or VarSet and drive features with expressions. For generated models, the script's parameter block is the source of truth.
- Fully constrain sketches; name bodies and features; put bought hardware in separate bodies.

Servo dummy and pocket helper (measure your servo and replace the numbers; ear and shaft positions vary by vendor):

```python
def servo_dummy(body=(22.5, 12.2, 22.7), ear_len=32.5, ear_th=2.5, ear_z=15.5,
                shaft_x=5.5, shaft_d=4.8, shaft_h=3.0, boss_d=11.5, boss_h=2.0):
    # body: L x W x H below the ears' top, origin at the body's rear-left-bottom corner (EXAMPLE values)
    b = Part.makeBox(body[0], body[1], body[2])
    ears = Part.makeBox(ear_len, body[1] - 0.4, ear_th, V(-(ear_len - body[0]) / 2, 0.2, ear_z))
    boss = Part.makeCylinder(boss_d / 2, boss_h, V(shaft_x + 0.0, body[1] / 2, body[2]))
    shaft = Part.makeCylinder(shaft_d / 2, shaft_h, V(shaft_x, body[1] / 2, body[2] + boss_h))
    return b.fuse([ears, boss, shaft]).removeSplitter()

def servo_pocket(servo, clr=0.25):
    bb = servo.BoundBox
    pocket = Part.makeBox(bb.XLength + 2 * clr, bb.YLength + 2 * clr, bb.ZLength + clr,
                          V(bb.XMin - clr, bb.YMin - clr, bb.ZMin))
    return pocket   # cut this from the housing; keep the cable notch separate
```

These helpers are illustrative and unrun; every servo number above is a placeholder, so overwrite with caliper data before use.

## 9. Pitfalls

- FreeCAD units are mm; `Volume` is mm^3 (divide by 1000 for cm^3).
- `translate` and `rotate` on a `Shape` modify it in place; use `.copy()` first when you need the original.
- `common()` of disjoint shapes may return a null/empty shape - `Volume` is then 0.
- Long boolean chains on complex shapes are slow: fuse small additions together first, then do one cut.
- A part that looks fine in the 3D view can still be non-manifold; always run `check()`.
- Do not draw everything through the GUI-only Sketcher for parametric scripts; Part primitives + booleans are simpler to drive from code. Use Sketcher/PartDesign when the user wants to edit the model by hand afterwards.
- Never call GUI APIs from `execute_code_async` threads.


## 10. Lessons from modelling a servo arm: patterns that worked and traps that cost time

**Pose-driven assemblies.** Build every part as a plain solid in the grab pose; keep a dictionary `W[name]`, a group map `GRP[name]` (static / upright / forearm / jaw ...) and one function `pose_placements(servo angles)` that returns one `Placement` per group. Then `set_pose()` sets `obj.Placement = P[GRP[name]]` for every object, and `world(name, pose)` returns a copy of the solid at that pose for checks. Rotation about a pivot is `Placement(base, Rotation(axis, angle), center)`; remember FreeCAD's positive rotation about +Y takes +Z toward +X, so a lift angle that raises the front is a rotation of minus that angle.

**Location vs geometry (the bug that moved the servos to the origin).** `shape.rotate()`, `shape.translate()` and `shape.transformShape(matrix)` change the shape's `Location`, not its geometry. If an object's `Placement` is then reset to identity, the position disappears. Either keep the Location and compose later Placements with the original (`pl.multiply(base)`), or bake it: `t = shape.copy(); m = t.Placement.toMatrix(); t.Placement = App.Placement(); t = t.transformGeometry(m)`. Do this inside the build script right after creating a part, and verify with a bounding box.

**Expression-driven parts.** `App::Part` placements can be driven from a `Spreadsheet::Sheet` alias, using semicolons inside `vector()`: `placement(vector(15; 0; 46); rotation(vector(0; 1; 0); -Controls.lift_deg))`. Prototype it on a throw-away document first; it worked, but Placement-per-group in Python was simpler to check and to animate with a `QTimer` macro.

**Macros.** `apply_pose.FCMacro` re-executes the top of the saved script up to a marker comment (to get the functions and parameters), reads the Controls sheet and sets the placements; `animate_arm.FCMacro` interpolates key poses at 20 frames per segment with a `PySide.QtCore.QTimer`. Test that the macro's placement equals the script's with `Placement.isSame(...)`.

**Interference checks.** Pairwise `common().Volume` is slow; prefilter with `BoundBox.intersect`. Keep a `frozenset` list of pairs that are meant to overlap (servo shaft in horn, screw in pilot hole, tooth mesh, pad squeezing the box) and skip them. Threshold 0.5 mm3. Separate groups that are rigid with each other, and check the rigid pairs once at the grab pose.

**Hole audit.** For a hole of nominal diameter D along an axis through the solid: the cylinder of radius D/2 - 0.05 must have zero common volume; the cylinder of radius D/2 + 0.25 must have some; the ring between D/2 + 0.05 and D/2 + 1.2 must be at least 97% solid.

**Orientation analysis.** `verts, tris = shape.tessellate(0.15)`; for each of six up-directions compute the area of triangles whose normal dotted with `up` is below -0.707 and that are not within 0.3 mm of the lowest plane (overhang) and those below -0.985 on the lowest plane (bed contact). Pick the orientation with the smallest overhang.

**Mass and torque from the model.** `volume/1000 * density * fill` per part; centre of mass of a compound via `Solids` weighted by volume; joint torque by differentiating the potential energy by +-0.05 deg.

**Tool behaviour.** The execute_code namespace persists between calls but not across an error-induced restart: save the script to disk and re-`exec` it. `execute_code` has a 90 s GUI budget by default; pass `timeout` (up to 1800) for sweeps. A call can time out on the client side while FreeCAD still executes it, so check the document before repeating. `view_name` accepts only Isometric, Front, Top, Right, Back, Left, Bottom, Dimetric, Trimetric. `saveImage(path, w, h, 'White')` writes an image on the user's PC. Files written by `execute_code` are on the user's machine; use `present_files` only for files in the sandbox.

**Planar prototype outside FreeCAD.** When FreeCAD is unavailable (or before it), model the arm as extruded slabs (Y range + XZ polygon) with shapely: two parts collide only if both their Y ranges and XZ polygons overlap. This finds the geometry (shoulder position, link lengths, crank) in minutes. Matplotlib then draws three poses and the Y stack for the document.
