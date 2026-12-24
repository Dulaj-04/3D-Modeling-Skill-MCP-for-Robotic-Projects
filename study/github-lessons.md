# Lessons from 666 GitHub robotics designs

Every design is one row in `github.csv`. File counts, part sizes and holes come from opening and measuring the files. The notes on joints, structure, drive, assembly and technique are Claude's reading of the pictures, measurements and build texts, not the designers' own words.

## What was studied

| | Round 1 | Round 2 | Round 3 | Total |
|---|---|---|---|---|
| Designs counted | 124 | 231 | 311 | **666** |

- 39,760 of the 45,227 design files in these projects were opened. The rest is listed under "Files that were not opened".
- They hold about 23,004 different own shapes longer than 15 mm. The median design has 25 own shapes of all sizes. With small pieces the count is 25,771, but that also holds screws, spacers and chips that were not named as bought parts, and versions of the same part.
- 251,617 holes were measured.
- 385 projects were looked at and not counted, each with its reason in `github-rejected.csv`.
- With the model sites log (518) and the competition log (247) the three logs hold **1,431** designs. No link is in two logs.

**By type:** robot arms 142, wheeled robots 60, four-legged robots 57, six-legged robots 34, joint, gearbox and motion modules 33, RC cars and tanks 31, drones and flying robots 30, hands and fingers 30, rovers and field robots 30, two-legged and wheel-legged robots 27, grippers and tools 26, exoskeletons 25, humanoids 20, prosthetics 16, underwater robots 16, delta and other parallel robots 14, climbing robots 10, other robots 65.

## How complex they are

Given by hand from the pictures and part counts.

| Level | Meaning | Designs |
|---|---|---|
| 1 | very simple, few parts | 5 |
| 2 | simple, one or two moving joints | 86 |
| 3 | complete small robot or arm | 225 |
| 4 | many joints, gearboxes or several systems | 229 |
| 5 | large or very detailed machine | 121 |

## How deeply each one was looked at

In round 3 all older designs were opened again with the same deeper method as the new ones. The column `study_depth` says it per design.

| Depth | Designs |
|---|---|
| Whole robot put together, pulled apart and cut open | 405 |
| Main module put together, pulled apart and cut open | 84 |
| All parts drawn and the main parts cut open, but no assembly was shared | 177 |

The assemblies hold 47,635 bodies. They came from SolidWorks assemblies (194), STEP (169), loose files already in place (46), robot descriptions (33), FreeCAD (27) and single merged meshes (17).

## How a design got counted

- Its files were really opened, its sheet of pictures was looked at, and a note was written by hand. A link, a star or a description does not count.
- Rounds 1 and 2 asked for at least 8 own parts. Round 3 also takes real robots with fewer parts (about 4 or more) and marks them by complexity.
- Copies count once, also under another name. Rebuilds of widely shared arms, spiders and hexapods were left out when they were recognised.
- **Designs with CAD made by an AI model are not counted**, because learning from them would be circular. 81 projects were left out for this. The test was AI co-author lines or agent files in the history together with scripted CAD, or the maker's own words. It is careful and not proof: some may be left out wrongly, and one may have slipped through. 37 of the 392 designs from rounds 1 and 2 were taken out, nearly all for this reason.
- Designs whose maker says "no AI" are not used.

## Limits, so nobody overstates this

**Made smaller in round 3**

- The old limit of 45 files per design is gone. A second look showed that the file picker still skipped files by name or folder (old versions, simulation models, the same part name in another format). Those were opened too, and they added 1,084 shapes of 15 mm or more that were not in the first count, mostly older versions, print plates and merged parts. They are in the column `extra_shapes`, not in `part_count`, and their holes are not in the hole numbers.
- SolidWorks files are read directly, so exact hole sizes now come from them too.
- All hole sizes are measured, not only the common ones.
- Nearly every own part that could be opened was drawn and looked at, instead of about 15 per design. For the 90 designs with more than 70 parts, the rest is on extra sheets.
- Heavy files that the clock cut off were opened again with more time.

**Still there**

- Wall thickness was measured in rounds 1 and 2 only (334 designs, in the `measured` column).
- 177 designs share no assembly, so how the parts sit together was read from parts and text.
- Pictures are small, one per part, so fine details can be missed. Very large assemblies are drawn up to about 450 bodies.
- Part counts are approximate. Bought parts were filtered by name, so some are still counted as own.
- Nothing was printed, built or strength tested by us. Contest results and test numbers are what the makers state.
- 294 designs state no licence, and some do not allow commercial use (`licence` column). Learn from them, but do not copy their files or publish the picture sheets.
- Files kept only as pointers (Git LFS), and Inventor, Fusion or Onshape files, could not be opened.

## Files that were not opened

Counted are STEP, SolidWorks part, FreeCAD, 3MF, STL and OpenSCAD files. The columns in `github.csv` give the same numbers per design.

| | Files |
|---|---|
| All design files in the 666 projects | 45,227 |
| Opened | 39,760 |
| Exact copies of an opened file (same content) | 3,258 |
| Could not be read, in 105 designs | 2,099 |
| Electronics symbol libraries | 46 |
| Readable but left out | 64 |

- **1,803 SolidWorks parts** are saved without a stored shape. Only SolidWorks itself could rebuild them.
- **258 files** are only pointers or broken links in the project, so there is nothing to download.
- **38 files** are print jobs without a model, empty meshes or damaged files.
- **64 files** belong to vul-os/zana, which is no longer online. Its 40 main files were opened before that.
- Nothing is left out because of time or a file limit.

## Numbers worth using

From 663 designs with measured holes. A size alone does not prove what a hole is for.

| Hole | Likely use | Designs |
|---|---|---|
| 1.5 to 1.8 mm | M2 thread cut by the screw | 354 |
| 2.1 to 2.4 mm | M2 clearance | 374 |
| 2.5 to 2.9 mm | M3 thread cut by the screw | 462 |
| 3.1 to 3.5 mm | M3 clearance (3.2 in 353, 3.4 in 255) | 528 |
| 3.9 to 4.3 mm | M3 insert or tight M4 | 525 |
| 4.4 to 4.6 mm | M4 clearance | 314 |
| 5.2 to 5.5 mm | M5 clearance | 342 |
| 6.0 to 6.5 mm | M3 screw head or 6 mm shaft | 507 |
| 22.0 to 22.4 mm | 608 bearing seat | 167 |

- **M3 is the standard screw** of small robots, by a wide margin.
- **Part size:** 43% of parts fit in 50 mm, 72% in 100 mm, 89% in 180 mm, 93% in 220 mm and 96% in 256 mm. By longest side, 321 of 666 designs fit a 220 mm printer completely and 398 a 256 mm one.
- **Play in assemblies:** most designers draw shaft and hole at the same size and add the play later or by hand. Where play is drawn, 0.2 mm is the usual choice for 3 to 5 mm shafts, 0.4 mm for loose 3 mm screws, and about 0.1 mm for 8 mm.
- **Bearings found most by size in the assemblies:** 608, then 625, then 623, 624 and 6802.

---

# 3D modelling techniques

Names in brackets are designs where it was seen.

## 1. Planning the model

1. Settle the layout before any detail: a hand sketch, then simple boxes and square tubes for motors, battery and links. (Waste Segregation Rover, ThumbE Robotic Arm, Search-Rescue-Quadruped-Robot)
2. Work in three levels: skeleton with the axes, envelope with the outer sizes, then the parts. Put each link's axis on its origin, so the joint table matches the CAD. (Akrobate hexapod robot, 6dof-robot-arm-simscape)
3. Keep every size that two parts share in one place, and let checks run on each change. (daidai biped, NEER-1-AUV)
4. Start from the load: choose bearings, screws and reducer first, then draw the housings round them. (Industrial-Robot-Design)
5. For something worn on the body, put a scan or simple cylinders for the limb in the file first and build round them with a gap. (Finger-Prothesis, G-Exo, hand_exoskeleton)
6. Model the world too: the field, a maze cell, a step or the opening the robot must pass. (magnum-mazebot, Rabosa_micromouse, robot-system-cad)
7. Model the sensor's view as a solid cone and look for overlap. (phoebot-cad, razbot, Gladiator-V0.5)
8. Model bought parts, plugs and cables as real shapes. Wires take more room than expected. (KOTTA-Mini, microsix-n10, arcby, Roboost-V2, NOVA2)
9. Model only the moving bars first and check the motion before drawing housings. (3d_printed_arduino_arm)

## 2. How parts are shaped

10. **Tub and lid.** Make a link an open tub that holds motor and belt, and close it with a lid. (Industrial Robot arm, SmallRobotArm, morris-robot)
11. **Split link.** Cut a link or servo box along its middle, so servo and cable drop in and both sides are held. (SirGrab, OMEN_robotarm, 3D-Printed-Robotic-Arm)
12. **Two plates with spacers.** Flat, stiff, printed without supports or cut from sheet. The spacer length sets the width. (3-DOF Robot Arm, Humanoid-Kicker-Sim, Hexapod-UCT-Masters)
13. **Flat walls with tabs, steps or ears.** Each wall prints flat and one can be opened. (3H-Robot, ZippyTheBalancingRobot, indoor-autonomous-system-cad)
14. **Tube plus printed knots.** Let tube carry the length and print only the joints. A new reach is then only a new tube. (Delta-Robot, Brazo-Robotico-WiFi, FORGE, Project-Zeta)
15. **Ribs, windows and truss** in the middle of a link, solid material at bearings and screws. (Armstrong SCARA, Delta_Robot_CAD_Design, RithwikJayanth)
16. **Bone and skin.** Let an inner bar or frame carry the load, and hang a light shell on it that can be changed for the look. (RoboArm, UDe, robot-penguin, OpenPerseverance)
17. **Seams of a shell** go along simple lines, with flanges, ribs or clips inside so no screws show. (zana, wano-bot, EVE-Social-Robot)
18. **Big parts on a small bed:** cut in halves, puzzle pieces or half lap joints, and tie them with rods or profiles. (RomniBot, happy_edu_cad_data, mathbot, tracked_robot_p2s)
19. **Split by material:** stiff plastic where loads go in, light plastic for skin, soft plastic for bumper and rollers. (Havoc-F-v5, QITOUS-VTOL, Vending_Machine_Robot-Parts)
20. **Wings:** one plane per rib, each rib drawn from the outline, with tubes through all ribs. (Tilt Rotor VTOL, agriwing-100)
21. **Soft parts:** draw the mould from the finished part. Tune the bend by the inner bone or by the slant between blocks. (Grasp Bionic Hand, robotic-octopus-arm)
22. **Bent parts as springs:** a thin shin or thin strips give spring and small turns without pins. (spiky-lizard-robot, Thruster-Orienting-Compliant-Mechanism)

## 3. How parts fit together

23. Hold every servo joint on both sides: horn on one side, bearing or pin on the other. This came back in all three rounds. (hexumi, SO-ARM100, 6-DOF-Robotic-Arm)
24. Sink the servo horn into the link. The shape carries the torque and the screws only hold. (citro, Robot-Arm, 5-DOF-Robotic-Arm)
25. Carry a turning base on a wide ring, a cone or loose steel balls, or on two bearings far apart, so the motor shaft gets no side load. (3D-printed-Robotic-Arm, RoboticArm_5DOF_servos, welding-robot)
26. Use teeth, castle edges, tabs or tongues for the force between two bodies, and screws only to keep them closed. (Cycloidal-Drive-Design, rc-auto)
27. Press heat inserts from the far side, so the screw pulls them in and not out. (3d-printed-fpv-drone-frame)
28. Use slots where a belt, a chain, a battery or a sensor must be set later. (SCARA, DR3, Arduino-FOC-balancer)
29. For fast changes use a bayonet, a quarter turn pin or one keyed centre piece. (eXploraVTOL, Bionic-prosthesis-on-Arduino, 2025_Transformable_Robot)
30. Fit a printed bush with a collar in every pivot, so the wear part is small and quick to change. (rocker-bogie-rover)
31. Clamp round motors between saddle and cap, or in a split ring that one screw closes. (mclaren-6wd-sumobot, Wall-Climbing-Robot)
32. Repeat one module: one leg six times, one drive for every joint, one bearing size in the whole robot. Make left and right the same part where possible. (Hexapod-Parker, brazo-robotico-6gdl, wheelbot-bp, Simple-Quadruped-Robot)
33. Give the deck one hole grid and design every tray and bracket to it. (HomeRobot-Hardware, ROS-Robot, Frindo)
34. Make the parts that break first separate and all equal, such as drone arms. (Hydrance Robotics drone, ArlosQuad)

## 4. Drives and balance

35. Keep motors at the hip, shoulder or base, and move the far joint with a bar, belt, cable or shaft. (miniQuad, coconuts, parallax-arm, SpiderHex)
36. Where a motor must sit further out, pick it by the weight it carries: biggest at the base, smallest at the wrist. (6-dof-robotic-arm)
37. Parallel bars keep a foot, claw or tool level with one motor less. (kame32, chess_robot, TRIS-1A-Delta-Robot)
38. Let a spring, gas spring or counterweight carry the resting weight, so the motors only move. (wheel_leg_robot, robot_2680_mechanical)
39. Offset or bend links sideways, so the arm can fold back beside its own base. (rover-arm, Compact-Robot-Arm-Arduino, 6-DOF-Robotic-Arm)
40. One gear between two racks, or one grooved cam disc, moves all jaws the same with one motor. (marco-arm, CubeRobot, ultrasonic-six-claw)
41. Hang finger cables on floating pulleys, so each finger stops when it touches. Lead each cable through the joint axis or its own thin tube. (UnderActuated_prosthetic_hand, dextrous_hand, Biomimetic-Human-Hand)
42. Cycloidal: draw the curve by script, set two disks opposite each other, and put bearings on the output pins. (cycloidal_gearbox, J2 Cycloidal Reducer)
43. Remove play with a ring in two halves that turn slightly against each other, or with a rope drive. (Anti-Backlash-Cycloidal-Actuator, Capstan-Drive, CapLeg)
44. Use the link shell as ring gear housing and bearing seat, or make the ring a separate insert when wear is expected. (robot-arm-lab, OpenTorque, master-slave-robot-arm)
45. Join left and right rocker by a bar over or through the hull, so the body stays at the middle angle. (EQM_MARSROVER, Space-Rover)
46. Print a jig for planets, magnets or joint zero angles, and a hand crank to feel the gears first. (wolf-actuator, Ironless QDD, AirExo-2)

## 5. Proving a fit before the big print

47. Print one coupon with every critical hole, pocket and screw. Several projects make it the first plate. (stewart-platform, daidai, robotarm, esp32-cleaning-robot)
48. Print a ladder of sizes and choose by hand. (vinhpham12 Quadruped, vertix, RobotArmEPQ)
49. Keep fit rings, pins and spacers as small separate parts, and change those instead of the big part. (kestrel, ZENITH-Z1, ShrimpROV)
50. Turn every part to its best print side in the file. (beep)
51. Weigh each version and keep grams, minutes and cost beside the model. (naminukas, Mano-Robotica)

## 6. Files, names and drawings

52. Number each part and its version in the file name, in order from base to tip. (RasPiBot, E0-ARM_V1.0, QBi)
53. Mark in the name whether a part is made or bought, and whether it turns or stands still. (open-elbow-exoskeleton, LoL-Robot, Heavy-Core-MK1)
54. Write the cut length in the name of every tube, and put count, material and side in the name of prints. (Rover_Com_Lidar, Spider Crab)
55. Keep parts from others in their own folder with their licence. (BRASVF)
56. Keep old versions with one line on why each changed. (Integrated-Joint-Actuator, OBR-2017)
57. Show three pictures for each assembly: closed, pulled apart, cut through the joint. (Integrated-Cycloidal-Actuator, SigGear)
58. Publish a light outer model beside the detailed one, for simulation and for people who only mount it. (SigGear, TinyDane)

## Learned from old versions and spare files

59. **One outline, two ways to make it.** Draw a leg plate once, then keep a 3 mm version for cutting and a thick version with hubs for printing. (carpentopod-v43)
60. **Change only the end that does the work.** Claws are redrawn on the same mounting plate, so a new try is one small print. (OBR-2017)
61. **Print a slice first.** Test the seal, pin seats or gear teeth as a ring, half or lid before the full housing. (wall-climbing-cad, Integrated-Cycloidal-Robotic-Actuator, samer-cyber Robotic-Arm)
62. **Rescale by family, not by percent.** For another size, redraw the plates or rings and keep screws, servo pockets and sensor clips the same. (rookidroid hexapod, makerspet 3d_models, gello_mechanical)

## Mistakes seen

- Printed crank shafts and pins broke, and square steel rod fixed it. (carpentopod-v43)
- The robot came out too heavy for its servos: 1.5 kg, with 1.2 kg as the new aim. (Robotic Studio biped)
- Solid block links add weight at the end of the arm. (hybrid 5-axis)
- Only STL shared, so nobody can change a size. Share STEP or the source as well.
- SolidWorks files saved without display data, or assemblies with missing parts. Others then see an empty model. Export a STEP of the whole assembly.
- Files behind pointers that no longer download. Test a download before publishing.
- No licence stated, so nobody knows what is allowed.

## Where the evidence is

- `github.csv`: the counted designs, with the exact version studied (commit), round, complexity and depth
- `github-rejected.csv`: the projects not counted, and why
- `github-holes.csv`: the measured hole sizes
- `github-contact-sheets.zip`: the picture sheets, for checking only. Never publish them, they show other people's designs
- `github-scripts/`: the scripts used and the raw notes (`round3/` for this round)

