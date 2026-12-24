# SG90 / MG90S Arm Design Patterns

How people actually design arms and grippers around 9 g micro servos, what they do to keep them light, and what goes wrong. Facts come from the sources named in each item (links at the end). Where a point is my own engineering inference rather than a source's claim, it is marked **[inference]**. This file is design knowledge; power and equipment notes are kept separately in `side-notes-power-equipment.md`.

## Contents
1. Builds studied
2. Architecture patterns
3. Joint design: what may and may not load the servo shaft
4. Mounting the servo
5. Horn and spline interface
6. Making it light (ranked toolbox)
7. Gripper patterns for micro servos
8. Assembly and calibration method
9. Failure catalogue
10. Checklist for a small pick arm
11. Sources

## 1. Builds studied

| Build | Servos | Structure | Notable design ideas |
|---|---|---|---|
| EEZYbotARM (Instructables / Thingiverse) | 3 x MG90S drive the linkage, 1 x SG90 grips | 20 printed parts, ABS or PLA | Servos sit low so the linkage moves the arm; brass tube bushings (4 x 3 mm) in the pivots; self-locking M4 nuts; hexagonal nut housings printed into the parts; optional ramp and holder parts |
| EEZYbotARM Mk2 | Larger, same idea | Printed, source CAD published on Onshape | Internal cable routing in the big arms, replaceable gripper on a quick coupler, vertical axis supported by spheres |
| MeArm | 4 x 9 g servos (base, left, right, claw) | Laser-cut 3 mm acrylic from an A4 sheet, M3 fixings; also seen in wood and 3D printed | Designed to be tolerant; **calibrate servos before assembly**; observers note most motor mass is not suspended |
| 4-DOF arm on MakerWorld (SG90 + MG996R) | 2 SG90 (elbow, wrist), 2 MG996R (base, shoulder) | SolidWorks design, 0.2 mm layers, 2 walls, 15% infill | Servo pockets modelled from caliper measurements; author says servos were **screwed directly into the plastic** and that held better than a printed-hole iteration; warns clone SG90s differ from spec |
| XRP servo arm (MakerWorld) | 4 x SG90 + 1 x SG-5010 | Two-axis arm plus dual-jaw gripper, M3 hardware | Shows a two-axis SG90 arm with a jaw gripper on a small wheeled platform |
| Berkeley ME102B project (2020) | SG90 at the wrist and gripper, MG995 at shoulder/elbow | Hollow carbon-fibre rods as links, printed servo housings | Puts the light servos at the far end **because they cut the moment on the other joints**; carbon tube gives stiffness per weight and hides the wires; press-fit ball bearing on the far side of the servo, retained because the servo screws to the housing |
| jjrobots printed gripper (Instructables) | 2 x SG90 or MG90 | 20% infill PLA, 623ZZ bearing, M3 bolts | **A rubber band closes the gripper**; the servo only positions it, because servos overheat if forced to hold force continuously. EVA foam on the claws. Deburr the parts: friction misaligns the claw |
| Drone-arm gripper on MakerWorld (SG90/MG90S) | One servo, gear + screw | 20 x 20 mm back pad with M2 holes 5 mm from the edge, M2 nylon screws | Deliberately **not truly parallel**: opens to the object size, then "ensnares" it; fine 0.12 mm layers for gears, 0.2 mm for the strong parts, gyroid in the arm |
| Micro arm with counterweights (Circuit Digest report) | Small servos | Printed, hollow cylindrical servo mounts, clamping cover plates, magnetic claw | Counterweights let small servos do the work of big ones |
| Forte 6-DoF arm (arXiv 2507.15693) | Larger motors | Topology-optimised printed links (upper arm 0.18 kg, forearm 0.11 kg) | Motors placed at the elbow to counterbalance; shows the payoff of stiffness-optimised, lightweight links (much bigger than a micro-servo arm, but the principles carry over) |
| Plymouth passive-parallel planar arm | Worm-gear motors | Carbon-fibre tubes, printed joints | Passive link mechanism keeps the end orientation fixed: the same idea as a parallelogram lift |
| NaBi servo mount (Hackaday) | Standard servo | Six printed parts wrap the servo | A bearing at the top spreads load to **both sides** of the joint, not only the horn |

## 2. Architecture patterns

1. **Servos as low and as close to the base as possible.** Actuators on the base with links doing the reach (EEZYbotARM, MeArm, the parallelogram arms in `research-survey.md`). The arm then carries links, not motors.
2. **Light actuators at the far end, heavy ones at the base** (Berkeley). In a small pick arm the far-end actuator is one 9 g grip servo; a heavier metal-gear lift servo sits on the chassis and adds no lever moment **[inference: its mass is on the axis]**.
3. **Passive linkages instead of extra actuators**: a parallelogram holds the gripper level for free.
4. **Fewer axes.** Arms for pick-and-place on line followers with two servos exist (see `research-survey.md`); every axis you add multiplies mass, wiring and calibration.
5. **Modular end effector**: a replaceable gripper on a quick coupler (EEZYbotARM Mk2) or a standard back plate with M2 holes (the drone gripper). Good for testing alternative jaws without reprinting the arm.

## 3. Joint design: what may and may not load the servo shaft

- A hobby servo's output shaft is a **torque** output, not a bearing. Community advice is that weight should not hang from the shaft; support the other side of the joint with a bearing, bushing or a second pivot so bending loads go into the structure (RobotShop forum, NaBi mount, Berkeley's press-fit bearing).
- Options from lightest to sturdiest: (a) direct on the horn for very light loads (gripper servo), (b) a pivot on the far side of the servo using a brass tube bushing or a 3 mm bolt through a printed boss (EEZYbotARM), (c) a small ball bearing (623ZZ, jjrobots), (d) a bearing on the far side plus a printed cross-brace.
- In a parallelogram lift most loads already go into the pivots; **only the driving link touches the servo horn**, and the load on it is small. Give the driving link a second support if the axis is long **[inference]**.
- A servo that presses the horn against the printed part must not also carry axial thrust: leave a small gap and a washer between the moving part and the servo case.
- Cantilevered internal supports sag: a hobby forum answer notes that if the internal structure is a cantilever it is "practically guaranteed" to sag, and suggests springs, rubber bands or a second servo to take load. Design load paths as triangles (gussets), not overhangs.

## 4. Mounting the servo

- Two accepted methods: **screws directly into printed plastic** (simple, and one builder found it held better than printed holes) or **screws into nuts in nut traps** (a Hack Club builder ran into having nothing to tighten into inside a hollow base and added nuts).
- Use M2 screws for the servo ears; an M3 screw is too big for the ears. Use washers to spread load on soft plastic.
- Wrap the servo body in a pocket that supports the ears and the flat sides, leaving the cable exit free; add a notch for the wire.
- Give thin walls behind the servo triangular gussets (the Stardance builder added two after judging a wall too thin).
- **Print a fit gauge first**: a small block with just the servo pocket and the ear positions. Multiple builders did this before printing the whole part.
- Servos differ by vendor and batch (body, ear position and thickness, spline). Measure the one you own and average several servos if you buy a batch.

## 5. Horn and spline interface

- Don't print a spline directly onto the shaft. One builder's new batch of SG90s had a smaller spline diameter than the last, so the printed hub was too loose. Advice from the same thread: design the limb to hold the **bundled horn** and print a pocket for it.
- Horns from MG90S servos tend to be stronger than horns supplied with SG90s, and horn thickness, shape and length vary. A common de-facto dimension is the distance from the bottom of the mounting tab to the top of the horn, which was fairly consistent across the servos one builder compared (verify on yours).
- The SG90 spline is reported as 21 teeth (M5Stack documentation).
- Cross-horn orientation matters: one builder mounted the horn upside down, which bent it and made noise; the raised circle faces the servo, the small centre screw only holds the horn to the servo, and the printed part is fixed to the horn with the outer screws.
- A 0.2 mm gap around the horn pocket and a chamfer at the entry make assembly easy (Otto DIY and other builders recommend a chamfer to help the hub go on).
- Keep the centre screw accessible so you can remove the horn without disassembling the arm.

## 6. Making it light (ranked toolbox)

Ordered by payoff for a lever arm; mass close to the lift axis costs little, mass at the tip costs a lot. `scripts/mass_budget.py` ranks your parts by mass x distance so you know where to cut first.

1. **Move mass to the axis.** Servos and heavy parts on the chassis, not on the moving arm (Berkeley, MeArm, EEZYbotARM).
2. **Delete parts, not grams.** Fewer parts means fewer screws, bosses and pins: use one servo per function, a passive parallelogram, and integrated features (nut traps, cable slots, back stop) instead of extra brackets.
3. **Put the lightest actuator at the tip** (SG90 at the gripper).
4. **Use walls, not infill.** Guides (Snapmaker, PrintPal, Creality) agree that perimeters do most of the load carrying; strength gains flatten above about 30-40% infill and 5 walls + 15% gyroid is reported stronger than 3 walls + 50% grid at the same weight. For a light arm print **3-4 perimeters and 10-20% gyroid** instead of dense infill.
5. **Shape links by load path**: I-section or channel cross-sections, rounded triangular windows in web areas, thicker around pivots only. Topology optimisation (as in Forte) is the professional version of the same idea.
6. **Carbon or aluminium tube for long links** if a link has to be long and stiff: hollow carbon rod gives stiffness per gram and a channel for wires (Berkeley, Plymouth). For links under about 80 mm, printed links are probably lighter to build; consider tube only if stiffness is a problem **[inference]**.
7. **Counterbalance the lever** with an elastic band or spring to cancel part of the gravity torque instead of buying a bigger servo (VEX forum answer; counterweight micro-arm; Forte). Note a counterweight adds mass; an elastic band adds almost none.
8. **Use thin, right-sized hardware**: M2 screws and nylon screws (jjrobots and the drone gripper both use small screws; the drone gripper used nylon M2 screws), short screws, no washers where not needed.
9. **Do not drill holes in load paths just to look light.** Lightening near screw bosses and pivots leads to cracks.
10. **Weigh everything.** Estimate with the fill factor, then replace estimates with weighed values.

Weight numbers seen: SG90 9 g, MG90S 13.4 g; printed micro-gripper and links in the tens of grams.

## 7. Gripper patterns for micro servos

| Pattern | How it works | Pros | Cons | Seen in |
|---|---|---|---|---|
| Gear-coupled claws | One servo turns a driving gear meshing with a driven gear; both claws pivot | Compact, symmetric, few parts | Jaws swing in arcs (angular), so the flat box contacts at an angle | EEZYbotARM, many MeArm-type claws |
| Parallelogram claws | Four-bar linkages keep the jaws parallel | Parallel faces; predictable path | More pivots and play; keep a true parallelogram (short drive links rotate claws inward) | PiWars gripper, UT wiki |
| Rack-and-pinion | Pinion drives two racks | Truly parallel, self-centring, simple force path | Sliding friction and printed-tooth tolerances | MakerWorld SG90 rack, GrabCAD |
| Servo opens, **elastic closes** | Servo positions the claw; a rubber band supplies the clamp force | Servo never holds a stall; force self-limits; compliant to size variation | Hold force is set by the band; needs a one-way (lost-motion) link between servo and jaw | jjrobots gripper |
| Sized-for-object hybrid | Parallel-ish jaws that open just enough for the object, then wrap | Small stroke, light | Only good for objects in a size range | Drone gripper on MakerWorld (25-35 mm objects) |
| Compliant / fin-ray fingers | Fingers bend around the object | Grip irregular shapes | Not needed for a rigid flat box; needs flexible filament | Various |

Design details that recur:
- **Foam or rubber on the faces** (EVA foam, TPU): PLA is slippery.
- **Deburr and test** for friction and alignment before assembly (jjrobots).
- **Back plate with a standard M2 hole pattern** so the gripper can be swapped.
- **Fine layers (0.12 mm) for gear teeth**, 0.2 mm for structural parts.
- **The servo should not stall on the object**: either elastic close, a position command just short of stall, or compliance in the jaws.

## 8. Assembly and calibration method

Adopted from MeArm's instructions and builder logs:

1. **Centre and mark every servo before mounting horns**: drive to the middle position, mark the case and the spline, then fit the horn so the mechanism sits at a known pose. Don't force servos by hand.
2. **Fit-check each printed part on the real servo** with the gauge print before printing the assembly.
3. **Dry-assemble** with all screws at half-tightness and cycle the mechanism by hand only as far as the printed stops, powered off.
4. **Set electrical limits inside the mechanical stops** by a few degrees.
5. **Cycle test** at low speed 20+ times and check heat, backlash, noise and screw loosening.
6. **Add thread-locker or a nylon-insert nut** to any screw that vibrates loose.
7. **Record** the calibrated pulse widths/angles for each pose.

## 9. Failure catalogue

| Symptom | Likely cause | Fix |
|---|---|---|
| Servo ears don't line up with the printed holes | Different servo batch or model | Measure the real servo; slot the holes 0.3 mm or model from caliper data; gauge print first |
| Printed hub slips on the spline | Spline dimensions vary by batch | Use the bundled horn in a pocket |
| Horn cracks or deflects | Thin SG90 horn; side loads | Use MG90S horn or a printed bracket around it; support the far side with a bearing/bushing |
| Arm droops or joint gap opens | Cantilevered structure; horn screw loose | Triangular gussets; second support on the far side; thread-locker |
| Servo jitters or hums | Horn not seated; friction in the mechanism | Reseat the horn; deburr parts; loosen tight pivots |
| Servo hot after a few minutes | Holding force continuously or stalling | Elastic close, command a position short of stall, add a counterbalance band |
| Gripper won't centre or scrapes | Deburring not done; asymmetric jaws; too little clearance | Clean parts; check symmetric geometry; add 0.3-0.4 mm slider clearance |
| Box slips | Pads too slippery or too small | TPU/foam pads, longer pads, check jaw gap vs box |
| Parts crack around screw holes | Thin wall, print orientation | Thicker wall around the hole, more perimeters, layers not across the screw axis |
| Arm too heavy for the servo | Mass at the tip | Move mass to the axis, shorten links, counterbalance band |

## 10. Checklist for a small pick arm

1. **Try "servo opens, elastic closes"** in a first mock-up. It suits a light object and removes the stall problem. The servo pushes the jaw open through a loose contact, a rubber band closes it, and the servo then backs off **[inference]**.
2. **Support the far side of each loaded pivot** with a brass tube or a small bearing (623ZZ).
3. **Take servo pockets from caliper measurements**, print a gauge first, and use a horn pocket, never a printed spline.
4. **Rank the masses with `mass_budget.py`.** The grip servo, jaws and gripper body matter most. Parts on the lift axis cost almost nothing.
5. **Counterbalance the lift with elastic** to cut torque without adding weight.
6. **Print settings:** 3-4 perimeters, 10-20% gyroid, 0.12 mm layers for gear teeth, 0.2 mm for the rest.
7. **Hard stops, and a channel for the wire** along the link.
8. **Centre the servos before mounting horns** and write down the poses.

## 11. Sources
- EEZYbotARM: https://instructables.com/EEZYbotARM ; Mk2: https://www.myminifactory.com/object/3d-print-eezybotarm-mk2-46620
- MeArm: https://www.hackster.io/benbobgray/mearm-robot-arm-your-robot-v1-0-326702 ; https://hackaday.io/project/181-mearm-your-robot ; https://community.robotshop.com/forum/t/mearm-open-source-robot-arm/6585
- 4-DOF SG90/MG996R arm: https://makerworld.com/models/3016491
- XRP servo arm: https://www.makerworld.com/en/models/2038087
- Berkeley ME102B project: https://edg.berkeley.edu/wp-content/uploads/2020/12/2020Fall_ME102B_williamsnicolas.pdf
- jjrobots gripper: https://instructables.com/Robotic-Arm-Gripper
- Drone gripper (MakerWorld): https://makerworld.com/models/218946
- Micro arm with counterweights: https://www.circuitdigest.com/node/23677
- Forte arm: https://arxiv.org/pdf/2507.15693v1.pdf
- Plymouth planar cobot: https://pearl.plymouth.ac.uk/handle/10026.1/20089
- Servo shaft loading: https://community.robotshop.com/forum/t/building-robotic-arm-with-servos-attaching-joints-to-horn ; NaBi mount: https://hackaday.io/project/158800
- Horn and spline variation: https://newscrewdriver.com/2020/12/28/notes-on-micro-servo-horn/ ; https://community.robotshop.com/forum/t/modelling-a-servo-spline/31313
- SG90 spline 21T: https://docs.m5stack.com/en/accessory/sg90_servo
- Hack Club SG90 arm devlogs: https://stardance.hackclub.com/projects/39190
- Sag and counterbalance discussion: https://www.vexforum.com/t/non-vex-robot-question/139129
- Walls vs infill: https://blog.snapmaker.com/blog/guide-to-3d-printing-infill/ ; https://printpal.io/wiki/infill-patterns-and-density ; https://www.creality.com/blog/how-to-make-3d-prints-stronger
- Otto DIY and Marty (SG90-based printed robots): https://github.com/Open-Hardware-Leaders/OttoDIY ; https://github.com/lizihan021/Marty-the-robot
- Beetlebot 5-DoF arm: https://github.com/Kartik-Singhal26/Beetlebot-Arm
