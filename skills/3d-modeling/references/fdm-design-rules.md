# FDM Design Rules for Small Mechanical Parts

Numbers are starting points gathered from published printing guides (GrabCAD FDM guidelines, PrintPal design guide, JLC3DP guideline, a university fab-lab tolerance table, UConn FDM guidelines, a Zbotic FDM spec sheet) plus common practice. Printers differ, so treat every value as a first guess and confirm it with a test coupon.

## Contents
1. Walls and features
2. Clearances and fits
3. Holes and fasteners
4. Orientation and strength
5. Overhangs, bridges, first layer
6. Materials
7. Weight estimation and lightening
8. Moving-part patterns (pins, sliders, gears)
9. Servo pockets, ears and horns
10. Test coupon checklist
11. Numbers for a small servo arm (CAD-checked, not yet printed)

## 1. Walls and features (0.4 mm nozzle)

| Case | Value |
|---|---|
| Absolute minimum, non-structural | 0.8 mm (2 perimeters) |
| Default | 1.6 mm (4 perimeters) - but see lightweight note below |
| Load-bearing | 2.4-3.2 mm |
| Best wall thickness | multiples of 0.4 mm (0.8, 1.2, 1.6, 2.0); other values force gap-fill and print weaker |
| Smallest reliable hole | about 2 mm |
| Smallest embossed/engraved detail | about 0.8 mm wide, 0.4 mm deep |

**Walls before infill.** Several printing guides (Snapmaker, PrintPal, Creality) agree that perimeters carry most of the load: raise the wall count before raising infill, gains from infill flatten around 30-40%, and one guide reports 5 walls + 15% gyroid beating 3 walls + 50% grid at equal weight. For light robot parts print **3-4 perimeters (1.2-1.6 mm) with 10-20% gyroid**, and add thickness (2.0 mm+) only around screw holes, pivots and the servo horn boss where load concentrates. Also add extra top/bottom layers (4-5) where a screw bears on a face.

## 2. Clearances and fits

Published values differ by printer quality, so pick by fit type and then test:

| Fit | Clearance per side | Notes |
|---|---|---|
| Press fit / tight locating | 0.0-0.1 mm | test first; may need force |
| Peg in hole for alignment | 0.1-0.2 mm | |
| Removable part, by hand | 0.2-0.3 mm | |
| Hinge, pin joint, slider | 0.3-0.5 mm | 0.4 mm is the common rule of thumb for average printers; go lower only on a printer you have measured |
| Parts printed already assembled | at least 0.5 mm total gap, and Z gap at least one layer height | |

Typical dimensional tolerance is about +-0.3 mm or +-0.5% on dimensions over 60 mm. Do not put two long printed dimensions in a stack-up that needs better than that.

## 3. Holes and fasteners

- Printed holes come out 0.1-0.3 mm small (worse when vertical, because of stair-stepping). Model the hole bigger, or drill/ream after printing where accuracy matters.
- Suggested modelling values for a 0.4 mm nozzle (verify on a coupon):
  - M2 clearance hole 2.3-2.4 mm; M2 self-tapping pilot 1.6-1.7 mm
  - M3 clearance hole 3.3-3.4 mm; M3 self-tapping pilot 2.5-2.6 mm
  - M3 hex nut trap 5.7-5.9 mm across flats, depth nut thickness + 0.3 mm
  - 3 mm pin/axle hole for a rotating joint: 3.4-3.5 mm
- Prefer a **nut on the far side** or a brass heat-set insert over printed threads. Avoid nuts slid in from the side where the joint carries load: in a [PETG pull test](https://www.cnckitchen.com/blog/helicoils-threaded-insets-and-embedded-nuts-in-3d-prints-strength-amp-strength-assessment) they held 86 kg, against 119 kg for an insert and 166 kg for a far-side nut.
- Leave at least 1.2 mm of plastic around a plain hole and 1.6 mm around an M3 heat-set insert.
- Printed threads below about M6 are unreliable.
- Servo mounting screws are small (about 2 mm self-tappers): put them into 2.0 mm+ thick material, not thin walls.
- Keep screw axes perpendicular to layer lines where possible so the layers are not pried apart.

## 4. Orientation and strength

- FDM parts are strongest along the layers (XY) and weakest between them (Z). Orient so the main load runs *along* layers - print a lever arm lying flat, not standing up.
- Pins and thin posts printed vertically snap at layer lines. Print them horizontally or use a metal pin (a 2 mm steel rod, paper-clip wire, or an M2/M3 bolt).
- Choose the flat face down. Add a 0.3-0.5 mm chamfer on the bottom edge to hide first-layer squish ("elephant foot"), which otherwise ruins sliding fits.
- Sliding surfaces feel best when the layer lines run along the direction of travel.

## 5. Overhangs, bridges, first layer

- Overhangs up to about 45 degrees print without support; horizontal bridges up to about 20-30 mm are usually fine. Round holes with horizontal axes print better as a teardrop or diamond shape.
- Design out supports inside small pockets - support material in a servo pocket or pin hole is hard to remove.
- Large flat bottom faces can warp on PLA/PETG - round the corners.

## 6. Materials

| Material | Use | Watch out |
|---|---|---|
| PLA | Default for light parts: stiff, accurate, cheap. Softens around 55-60 C | Brittle; low friction on many surfaces; do not leave a robot in a hot car |
| PETG | Tougher, slightly flexible, better for snap parts and pins; usable to about 70 C | Stringing; sticks to itself in tight clearances |
| TPU (flexible) | Grip pads, bumpers, soft fingertips | Slow to print; print pads as separate parts and glue or clip them |
| Nylon/carbon-filled | Gears and high-wear parts | Needs dry filament and an enclosure |

PLA has a low friction coefficient against many object surfaces, and a study on robot jaws found flexible printed inserts raise grip. Use TPU or rubber-sheet pads on gripper faces.

## 7. Weight estimation and lightening

- Mass estimate: `mass_g = volume_cm3 x 1.24 (PLA) x fill_factor`. For small parts with 3 perimeters and 10-15% infill the fill factor is roughly 0.5-0.7. **This is an estimate**: weigh the first print and correct the factor. `scripts/mass_budget.py` keeps the table and ranks parts by mass x distance from the lift axis, which is what actually costs servo torque.
- Lightening that survives printing: pockets/windows with 45 degree tops, ribs instead of solid plates, rounded triangular cut-outs in links, thinner walls away from load paths.
- Layer height by function: 0.12 mm for gear/rack teeth and fine fits, 0.2 mm for structural parts (as used by a printed SG90 gripper on MakerWorld).
- Deburr sliding and pivoting surfaces before assembly: burrs alone can misalign a claw (jjrobots gripper build notes).
- Do not lighten around fasteners and pivots. Compare the mass budget against the servo torque budget, since mass at the end of a lever costs torque twice (weight x arm).

## 8. Moving-part patterns

- **Pin joint:** pin hole 0.3-0.4 mm larger than the pin; boss around the hole at least 2.0 mm thick; a washer or 0.5 mm gap between rubbing faces; retain the pin with a printed head, an E-clip, or a nut and a lock.
- **Slider/rail:** T-slot or dovetail with 0.3-0.4 mm clearance on every sliding face; keep the stroke guided over at least 1.5x the slider width to avoid jamming; a light smear of dry lubricant helps PLA.
- **Rack and pinion / gears:** meshing gears need the same module and pressure angle; centre distance = (z1 + z2) x m / 2. For printed gears use module 1.5-2 (robotics range 1.5) and add 0.1-0.15 mm backlash. Add a spline or D-shaped bore matched to the servo horn, plus an M2 set-screw or a screw through the horn.
- **Servo horn interface:** model the horn's actual outline (star spline on SG90/MG90S) as a pocket in the printed part and screw through both; a friction-only fit will slip.
- **Hard stops:** add printed stops at the end of each joint's travel so a firmware error cannot drive the mechanism into itself.

## 9. Servo pockets, ears and horns

- Model the pocket from **caliper measurements of the servo you own**; clone servos differ in body size, ear position and ear thickness. Average a few if you have a batch.
- **Print a fit gauge first**: a small block with only the pocket, the two ear-screw holes and the cable notch.
- Ear screws: M2, either self-tapping into 2 mm+ plastic or into nut traps. Use washers on soft plastic.
- Do not print a spline onto the shaft; make a pocket for the servo's own horn with about 0.2 mm clearance and an entry chamfer. Keep the centre screw reachable.
- The far side of a loaded pivot gets a bushing or small bearing, so the servo shaft carries torque only.

## 10. Test coupon checklist

Print a single small plate containing: a row of holes at 0.1/0.2/0.3/0.4 mm oversize, a slot and a mating tab at 0.2/0.3/0.4 mm, the servo pocket, and one gear or rack tooth section. Measure with calipers, write the results down, and update the clearance constants in the model. Print the coupon in the same material, layer height and orientation as the real part.


## 11. Numbers for a small servo arm (CAD-checked, not yet printed: confirm with a coupon)

* Pivot: M3 x 16 ISO 4762 bolt + DIN 985 nylock, **4.0 mm OD x 0.45 mm brass tube** (3.1 mm bore) as a bushing, **4.1 mm holes** in the printed parts, parts turn on the tube; tube length = stack height.
* M3 clearance 3.4 mm, M2 clearance 2.4 mm (ISO 273 medium), M2 self-tapping pilot **1.6 mm** in PLA/PETG, at least 3 mm engagement, at least **1.2 mm of plastic around every hole** (checked in the model; all are plain holes, an M3 insert needs 1.6 mm).
* Servo ears: M2 x 6 into a 4 mm wall (3.5 mm engagement); horn screws M2 x 4 from the horn side into 1.6 mm pilots; keep a 2 mm floor under a horn pocket.
* Servo pocket 0.3 mm clearance; horn pocket 0.2 mm oversize; slide clearance 0.35 mm, pin clearance 0.2 mm (to be replaced by the coupon values).
* Orientation rules that fell out of the overhang analysis: links and arms flat on their large face (pivot holes then print vertical and round); a gripper body printed plate-down with its jaw growing up needs no supports; a jaw that is an L (plate + wall) prints on the plate with the wall growing up.
* Pads: 5 mm soft EVA foam or rubber (Shore A 30-50), glued on; TPU at 85A also works. Soft pads let the servo's +-1.5 deg error show up as 1-2 mm of squeeze instead of a lost grip.
* Material for loaded parts: PETG (tougher at the pivots, takes more heat). It loses more bolt tightness than PLA (11.5% against 3.3% in a [one-week M6 test](https://www.mdpi.com/2073-4360/13/23/4132)), so clamp on the brass tube, not on plastic, and retighten; PLA is fine for fit tests. 0.4 mm nozzle, 0.2 mm layers, 4 walls, 30-40% gyroid; links 3-7 mm thick come out effectively solid.
