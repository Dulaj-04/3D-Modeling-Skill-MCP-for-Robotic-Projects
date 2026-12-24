# Lessons from 518 robot designs on 3D model sites and open collections

Every design is one row in `model-sites.csv`. Part counts, sizes and hole sizes come from measuring the files. What is "clever" and the lesson are Claude's reading of the shape, not the designer's own words.

## What was studied

| Source | Designs | What the files are |
|---|---|---|
| Sketchfab | 225 | whole assemblies as display meshes |
| GitLab | 146 | open projects, STL and real CAD |
| Thingiverse (open data set) | 95 | printable part files |
| MuJoCo Menagerie | 21 | official robot models, simplified shapes, true joint data |
| Zenodo | 18 | research robots, many with real CAD |
| NIH 3D | 13 | prosthetics and one exoskeleton |
| **Total** | **518** (308 from rounds 1 and 2, 210 new) | 12,497 files opened, 12,186 own parts, typically 13 per design |

- **Complexity:** 173 simple, 202 medium, 143 complex.
- **Kind:** 444 designs remain if drones, RC vehicles, prosthetics and exoskeletons are left out.
- **Not counted:** 345 designs were opened or checked and left out, with the reason in `model-sites-rejected.csv` (decorative, too few parts, repeated, not a robot, scans, CAD made by an AI model).

### How deep each design was studied

In round 3 all earlier designs were opened again and studied the same way as the new ones.

| Depth | Designs | Meaning |
|---|---|---|
| Full | 297 | seen whole, pulled apart, and every different part whole and cut open |
| Parts | 201 | every different part whole and cut open, but the files hold no assembled robot, or only a section of it could be put together |
| Simplified shapes | 19 | official robot models without inner detail, no open CAD found |
| Previews only | 1 | Inventor files that could only be seen as preview pictures |

### Gaps filled after round 3

- SolidWorks files are now read directly. Before, they were only seen as preview pictures. 22 SolidWorks robots were put together from their files and seen whole, pulled apart and cut open.
- All 146 GitLab projects were downloaded again and compared with what had been opened. GitLab and Zenodo files that a cap or the file picker had skipped were opened: other formats, files with the same name but other content, scripts and flat cutting drawings.
- The smaller parts of 26 very large Sketchfab assemblies were looked at on extra sheets. Most are bought screws, bearings and electronics.
- 126 designs have a new note, marked "Later look" in the log.

## Limits that remain

- The reason for a technique is Claude's reading of the shape. Nothing was printed, built or strength tested.
- In 32 very large designs about 3,850 of the smaller parts were only measured by script. Most are bought parts, small electronics or further versions of a part that was looked at. The largest of these are Sentinel, Retailor, Perseverance, BAGEL and the parts library of the ILITE 2013 robot. In 8 assemblies from LEGO or VEX parts the smaller pieces, about 240, were skipped because they are bought bricks and kit parts.
- **Files that stay closed:** of the CAD files that Claude can read, 9,172 of 9,583 in the 146 GitLab projects opened. The other 411: 282 SolidWorks parts were saved without a stored shape, 70 STEP files are only lists that point to other files or are empty, 37 are damaged, empty or have no solid, 13 are script libraries without a shape of their own, 5 are in the AMF format, and 4 scripts do not build or take too long.
- Another 3,015 files are in formats that need the maker's own program: Inventor 2,413, Solid Edge 342, Fusion 86, AutoCAD 83, SketchUp 51 and others 40. For about half of them (1,538) the same part name was opened in another format. Eirbot 2018 has only Inventor files, so it is still known from preview pictures only.
- Five SolidWorks robots could only be put together in part (Ono, OpenAstroTracker, Coupe de France robot, SCARA arms, F3 hand). In some others, missing or closed parts show as plain boxes.
- For 19 of the 21 official robots no open design files were found, only simplified shapes.
- The true scale of Sketchfab models is not stated, so no hole sizes were taken from them.
- Most files are meshes or finished solids. The order of the modelling steps was only visible in some of the projects with FreeCAD or SolidWorks files.
- Own part counts are estimates by eye and script. Bought parts are left out as well as possible.
- 84 projects state no licence. They were only looked at. Several others allow non-commercial use only. Nobody's files are copied into this project.
- Thingiverse, Printables and GrabCAD were not scraped, because their terms do not allow it. Thingiverse designs come from an open research data set, so they are from 2011 to 2015. Sketchfab designs go up to 2022. On Zenodo, about 60 automated searches were made before Claude read that its rules ask crawlers not to use the search address. After that only allowed addresses were used, with pauses.
- **CAD made by an AI model is not counted.** 89 of the 146 GitLab projects ended before November 2022, when such tools were not yet around. For the other 57 the commit history, the main text files and the CAD scripts were searched. For Sketchfab the titles, descriptions and tags were searched, and for Zenodo the pages of the 15 newer records. Two were taken out (autonomous-car, cable_cam). In Bajols submarine an AI tool is named only for software commits, so it stays.
- This check can only find AI use that the maker shows. 57 GitLab projects have work from November 2022 or later, and so do some Zenodo records, so hidden AI use there cannot be excluded. The Thingiverse designs end in 2015 and the Sketchfab ones in 2022. The NIH 3D pages and the official robot models were not searched for it.
- Designs tagged "no AI" were left out. A tag added later cannot be seen.

## Modelling techniques from the deeper study

### Shaping a link or an arm
1. Build a leg or arm link from a tube, two end fittings and a thin cover, not from one solid (Agility Cassie).
2. Make a link narrow in the middle and wide at the joints, where screws and bearings need the material (I2RT YAM).
3. Cut windows along the load paths in long links and leave the area around bearings full (Berkeley Humanoid, Adam Lite).
4. Use an I-shaped beam with cross ribs for a leg that bends in one direction (Google Barkour).
5. Use an open channel with closed ends when motors and wires must stay reachable (PAL Talos).
6. Two flat side plates and a printed core make a link that is easy to build and stiff in twist (reBot DevArm).
7. Put the same joint housing at both ends of a link and a plain piece between. Only the plain piece changes for a new length (Retailor, ARX L5).
8. Draw one joint can in three sizes, large at the base and small at the tip (3D-6DOF-Robots).

### Brackets and joints
9. A C-shaped bracket that runs from the servo horn to the idler side supports the joint on both sides with one part (LEAP Hand).
10. A ring with a flat flange at 90 degrees holds a round motor and gives the seat for the next joint (Berkeley Humanoid).
11. Alternate a fork and a single web along a linkage, so that all links stay in one plane (Robotiq 2F-85).
12. A wide thin bearing around a hollow joint is stiff and lets the cables pass through the axis (BetaBots V4).
13. Print the output gear and the bracket as one part to save a coupling and its play (ToddlerBot, UTEC robot).
14. Cut the shape of the servo horn into the next link, so the shape carries the torque and not the screw (Bras robotique).
15. A tab in the edge of a turning disc can be the end stop and the home position (camera gimbal).

### Fits, clips and closing parts
16. A square pin head in a square seat stops the pin from turning, so the wear stays in the moving link (Phoenix Hand).
17. A split pin with a small lip replaces a screw and needs no tool (Raptor Reloaded).
18. A flat strip with a round bead on each end slides into slots and works as a hinge (Forefinger Gripper Hand).
19. Give the critical part in several sizes with steps of 1 to 2 mm and choose after a test print (Osprey Hand). MotoGripper does this with link lengths of 37, 38 and 39 mm.
20. Use separate printed bushes. When a joint wears, only the bush is changed (Lobster Thumb).
21. For printed gears, move the tooth faces back by a small offset on a copy and keep the exact part too. MindBot uses 0.2 mm.
22. A spring that presses two small gears together removes the play without tight tolerances (Trillium II).
23. Give slices of a round housing the same ear pattern, so the same long screws close the whole stack (Dexter arm).
24. Use slots, not holes, where belt tension or balance must be adjusted (Masterarbeit arm, S-ROV).

### Splitting big parts and saving weight
25. Split a large ring into segments that carry their own screw posts and clip tabs (BABOT).
26. Cut a wide base into segments with dovetail edges, with ribs running like rays from the motors (Robotont 3).
27. Give a long part whole and also split with two pegs, for smaller printers (Kwawu Arm).
28. A hexagon mesh between solid side rails gives a light and stiff floor (racing line follower).
29. Fold or lift the edge of a thin plate by a few millimetres to stiffen it (ROBOTIS OP3).
30. Print a cover flat and bend it warm over a form when the shape is long and curved (Po Arm).
31. Build closed boxes from flat plates with tabs and slots (Octapod, ROBOPharma AGV).

### Working method in the CAD program
32. Place the real servo, motor and horn models in the assembly first and cut the pockets from them (M.A.T Quadruped, LureBot).
33. Start an assembly with simple blocks of the right size and replace them later with real parts (ILITE 2013 robot).
34. Draw one section with parameters and scale it. One trunk ring gives 18 sizes in SpiRob, and one wing section gives the whole SkyTitan wing.
35. Scale fingers only in length, so pins, cord holes and joint widths stay equal (Zero Arm).
36. Repeat the hole pitch of the bought frame system in all own parts (pipe inspection robots).
37. Model soft skin as its own body with an even gap over a hard core (Shadow DEX-EE, MK4 Hand).
38. Model the inside of an air chamber as a separate core that hangs in the mould (breathing soft robot).

### New in round 3: seen when parts were cut open
39. Put the critical angle in one small wedge part. Another angle then needs one new print and not a new frame (ball balancing robot by matfij). OpenAstroTracker does the same with holders for 20 to 50 degrees from one model.
40. Give a lid a step that sits inside the box wall. The seam closes and centres itself (RC submarine).
41. Leave rod seats open at the top and close them with a plain plate. The seat prints flat and clamps well (XY table).
42. Hold a round motor in a slit cup instead of with screws when the frame must stay very light (PIXXY quad).
43. Print a spring as a flat zigzag or a leaf on its side, so that the layers run along the bending direction (OpenRC shocks, leaf spring chassis).
44. End a printed hinge pin in a cone that sits in a cone hole. It prints without support and snaps in (parametric drive chain).
45. Use square axle ends in square holes to carry torque without glue or key (differential gear system).
46. Herringbone teeth keep gears in line along the axis, so side plates can go (gear bearing).
47. Cut the bearing race into the gear or ring itself when a large bearing would be too expensive (three-axis camera slider).
48. Break the edge of a snap tray into short clips, so each clip can bend alone (BoboBOT).
49. Stand one flat plate on edge under another. Two flat cuts become a stiff frame (interlocking truss drone).
50. After removing material keep the rings around the holes and the two outer edges. That is where the load stays (LX-16A servo frame in three versions).
51. Cut a tall body into horizontal rings, so each ring prints flat without support (LearnBot).
52. Build a link from two shells where one carries all parts and the other is only a lid (robot arm by T. Clarke).
53. Loft a hull between station sketches and cut the inner frames from the same loft, so they fit the skin (speedboat hull).
54. Model the casting mould together with the part, so both share one diameter (line follower 18F45K20).
55. Stack gear stages as equal slices, each with its own ring gear and the same screw ears. The ratio changes by adding a slice (three stage planetary gearbox, tiny planetary set).
56. Let one printed corner do three jobs: join two profiles, hold the bearing, hold the motor (State electric vehicle chassis).
57. Place every screw and its length in the assembly before printing, so clashes show on the screen (omnidirectional robot by marcin52).

### New from the gap round: SolidWorks files, skipped files and small parts
58. Draw the shell so that it is also the frame, with posts and motor seats inside. No separate skeleton is needed (DeepMind arm, two whole arms seen in one assembly).
59. Print many small parts on one thin frame, joined by small bridges, like a model kit. Nothing gets lost and one print holds a full set (DeepMind hand).
60. Make each arm link from two flat 3 mm plates with the belt wheels between them. The motors stay low in the base and only belts run up the arm (3ARA robot arm).
61. Hang the hip servos between two body plates, so both ends of every hip axle are held (M.A.T Quadruped).
62. Give flat plates open half-depth notches. Two plates then slide into each other at a right angle before any screw goes in (V1 research ROV, Octapod with U-shaped clips on top).
63. Join two shafts with a toothed plug in a toothed socket. They slide together along the axis but cannot turn against each other (Mirror actuator).
64. Give a cord spool an hourglass groove, so the cord runs to the middle by itself (wall plotter).
65. Put slanted slots in two plates that lie on each other. The same screws then set angle and height together (adaptive pedal tray).
66. When a snap or spring force is unknown, draw one family and test it: five clip openings in LibreCube, five spring wire sizes in the pedal tray.
67. Make a finger as one print with thin bending webs as joints, and lead the cord over small bearings on steel pins at each joint (F3 hand).
68. Give a sliding jaw a long guide leg, so it cannot tilt under load (WiLi gripper).
69. Let one rule set the whole series: every rib and bar of the tensegrity arm is about 6 percent shorter than the one before, and the rat robot spine shrinks 0.25 mm per piece.
70. Keep one hub and change only the outer size of a belt wheel. The hRobot arm has ten wheels from 32 to 46 mm to tune one joint.
71. Set a chain wheel away from its plate with short pieces of square tube, a cheap spacer that also keeps the bolts straight (PSAS mount).
72. Bend thin sheet into a ball guide and hold its curve with comb-shaped spacers (ILITE FIRST robot).
73. Cast rubber tyres on the hub in a small two-part mould and press a flat star key in the hub face against slipping (Racing line follower).
74. Hang each foot on a ball joint, so it settles flat on the wall or floor (gecko robot).
75. Model the surroundings too: a human body form for arms, a flight course with gates for a drone, so space and reach show on the screen.
76. Keep a plain box or cylinder twin of every detailed part for collision checks (Myorobotics, Melman, emu arm).

## Numbers worth using

**Holes**, from the 264 designs with readable hole sizes in mm (a size counts when it appears at least twice in a design):

| Used for (Claude's reading) | Range | Designs |
|---|---|---|
| M3 screw goes through | 3.1 to 3.7 mm | 187 (most common 3.2 in 111, then 3.5 in 91) |
| exactly 3.0 mm | 3.0 mm | 164 |
| screw cuts its own thread in plastic | 2.5 to 2.9 mm | 132 |
| M4 screw goes through | 4.1 to 4.6 mm | 125 (4.2 in 66 and 4.5 in 67) |
| M5 screw goes through | 5.1 to 5.6 mm | 106 |

- Do not copy 3.0 mm for a free M3 fit. It needs drilling, or it was meant for a tight pin.
- Mesh holes are polygons, so the true gap can be slightly smaller than the number.

**Part size**, from 6,173 different parts with sizes in mm: 78% fit within 100 mm, 88% within 150 mm, 93% within 200 mm and 94% within 220 mm.

**Walls:** most cut parts show 2 to 4 mm. In the 44 Thingiverse designs of round 1 that were measured by script, the median wall was 4.1 mm and the middle half was 3.3 to 5.9 mm. Light shells use 1.5 to 2.5 mm, motor and bearing blocks 5 to 8 mm.

**Reuse:** in the 94 Sketchfab assemblies of round 1 a typical design has 2.7 bodies for every different body.

## Lessons by subject (first 139 designs)

### Structure and chassis
1. Use two plates with spacers. Motors, servos and shafts are then held on both sides (PhantomX, LozBot, Sentinel).
2. Keep looks and load separate: a skeleton carries the force and the shell clips on (Mars Rover on a car body, HR-OS1).
3. Place battery and motors first, at axle height and near the centre (Xbot, container AGV).
4. Split a long chassis into two ends and a middle section, so one part changes the length (TOM Tri-Track).
5. Let one part do several jobs when assembly time matters (Project Rover v4 clips four motors into one plate).
6. For rough ground choose early between rocker-bogie arms, a pivot in the middle of the body, or legs that move (YADRO, 4Track, Bbot).

### Mounts and joints
7. Never let the motor or servo shaft carry the arm. Put a bearing or a second support on the opposite side (ROFI, FOBO, RobotArm by JMacMullen).
8. Choose one servo and one screw size, then repeat that bracket (Hephaestus, HEXAPODO).
9. Isolate the motor-specific shape in one small bracket or hub, so a new motor changes one part (Botmobile, ESRA face).
10. Define one tool flange and fit every tool to it (Fixbot).

### Arms
11. Keep heavy motors low. Send motion out with parallel links, belts or a five-bar linkage (EEZYbotARM, SCARA Draw, CNC SCARA).
12. If the tool must stay level, parallel rods do it without a wrist motor (Yaskawa MPL160).
13. Taper the arm towards the tip and open up the outer links first (Adam, the two-axis truss arm).
14. A pair of side plates with spacers is the simplest stiff link. A closed box is better against twist (6-axis arm, 5 DOF arm).
15. Mass behind the elbow or a spring at the shoulder lowers the load on the motor (Yaskawa MC2000II, micro arm).

### Grippers
16. Choose the drive by the job:

| Need | Mechanism | Studied in |
|---|---|---|
| Both jaws move equally, one servo | Meshing sector gears | Laser Cut Servo Gripper II |
| Jaw faces stay parallel | Parallel links | Gears Gripper, VEX claw |
| Even force over a long stroke | Two racks and one pinion | Rack-Pinion Gripper |
| Holds with the motor off | Worm gear | Worm Gears Gripper |
| Fine, slow motion | Spiral cam | Spiral Actuator Gripper |
| Centres round objects | Three links on one disc | Picking Claw |
| Soft or odd shapes | Ribbed flexible fingers | Robotic Gripper Design |

17. Support jaw pivots between two plates.
18. Cord-driven fingers always need an adjustable tensioner (Cyborg Beast).

### Walking robots
19. Design one leg as a module, check it, then repeat or mirror it (Akrobat, Mini Quadruped).
20. A four-bar or rod-linked leg saves motors. Check the foot path before drawing parts.
21. Reserve the battery position early, because it decides balance (FOBO).

### Tracks and drives
22. Always include track tension adjustment as a slot (Universal Tank Tracks).
23. Supply a tight and a loose version of parts that fit on a pin (Wifi Camera Tank: 2.9 and 3.0 mm).
24. Make the driven and idler wheels the same outside and different only at the hub.
25. Repeating one double gear gives a high reduction from few different parts (10 to 40 teeth, four stages, 1:256). Check the last stage for torque.

### Printing and assembly
26. Split parts by print direction as well as by function, and hide screw tabs inside the split.
27. Put the quantity in the part name, such as "Motor adapter x6".
28. Name every moving part after its joint and put its origin on the axis (ExoMars model).
29. Make the part that breaks first separate and cheap: drone arms, wedge blades, fingertips.
30. Keep wear and tuning parts as a family of sizes on one mount (OpenRC gears with 20 to 23 teeth).

## Suggested checks for the 3d-modeling skill

- Is every rotating joint supported on both sides?
- Do left and right parts come from one mirrored model?
- How many different parts are there, and could two become one?
- Does each part fit the printer bed, and if not, where does it split?
- Which part breaks first, and can it be replaced alone?
- Is there a way to adjust every track, belt and cord?
- Can the battery and board be removed without taking the robot apart?
