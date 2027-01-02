# Rules from real designs

**Designs:** 1,431 robotics designs, 666 from GitHub, 518 from model sites and open collections (Sketchfab, GitLab, Thingiverse, MuJoCo Menagerie, Zenodo, NIH 3D) and 247 from robot competitions. They include drones, RC vehicles, prosthetics, exoskeletons and gearboxes. Files were opened and measured by script, and pictures of the parts were looked at. **Makers:** 200 YouTube videos from 123 channels, 191 studied through the full transcript (70 of them also through 20 still frames each) and 9 silent ones through still frames.

These are the details behind "Think like an experienced robot designer". The name in brackets is one example: a design, or a channel marked "video". The rules are Claude's reading of the shapes and of what makers say. Video numbers are the maker's own claims. Claude printed and tested nothing, so treat this as common practice, not proof. Check the licence before copying any shape.

## Common sizes

| Size | What the designs use |
|---|---|
| Free hole for M3 | 3.2 mm (353 of 663 GitHub designs with measured holes) or 3.4 mm (255). Suggest 3.4 for FDM, 3.2 on a printer known to be accurate |
| Exactly 3.0 mm holes | In 465 designs, for tight fits or drilling. Never use 3.0 for a free M3 screw |
| M3 screw cutting its own thread | 2.5-2.9 mm |
| M3 heat-set insert | 3.9-4.3 mm is common in the designs; the insert's datasheet decides, see below |
| Free holes for M2, M4, M5 | 2.1-2.4, 4.4-4.6 and 5.2-5.5 mm |
| Seat for a 608 bearing | 22.0-22.4 mm |
| Measured thickness | Typical 4.0 mm, middle half 3.0-5.5 mm (measured in 581 GitHub and competition designs) |
| Part size | 89% of GitHub parts fit in 180 mm, 96% in 256 mm |

## Standard hardware sizes

In mm, from the open PD Warehouse library (read 2027-01-02). The insert table was also checked against the makers' own pages, and bearings 608 and 623 against SKF. Heads and nuts are the largest the standard allows, so pockets need clearance on top.

| | M2 | M2.5 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Free hole, close / normal / loose | 2.2 / 2.4 / 2.6 | 2.7 / 2.9 / 3.1 | 3.2 / 3.4 / 3.6 | 4.3 / 4.5 / 4.8 | 5.3 / 5.5 / 5.8 |
| Hole to tap in metal | 1.6 | 2.05 | 2.5 | 3.3 | 4.2 |
| Socket head ISO 4762, width x height | 3.98 x 2 | 4.68 x 2.5 | 5.68 x 3 | 7.22 x 4 | 8.72 x 5 |
| Its hex key | 1.5 | 2 | 2.5 | 3 | 4 |
| Button head ISO 7380-1 | - | - | 5.7 x 1.65 | 7.6 x 2.2 | 9.5 x 2.75 |
| Countersink for ISO 10642, 90 degrees | - | - | 6.72 | 8.96 | 11.2 |
| Hex nut ISO 4032, flats x height | 4 x 1.6 | 5 x 2 | 5.5 x 2.4 | 7 x 3.2 | 8 x 4.7 |
| Lock nut DIN 985, height | - | - | 4 | 5 | 5 |
| Washer ISO 7089, width x thickness | 5 x 0.35 | 6 x 0.55 | 7 x 0.55 | 9 x 0.9 | 10 x 1.1 |

A flat screw's length includes its head; the other screws are measured from under the head.

**Heat-set inserts, by the code on the packet.** Depth is for a blind hole: insert length plus 1 mm. Ruthex says printed holes often come out 0.2 to 0.3 mm small, so print a test hole.

| Insert | Hole | Depth | Plastic around it |
|---|---|---|---|
| M2 x 3 CNC Kitchen; M2 x 4 ruthex | 3.2 | 4; 5 | 1.3 |
| M2.5 x 4 CNC Kitchen | 4.0 | 5 | 1.6 |
| M3 x 5.7, both makers | 4.0 | 6.7 | 1.6 |
| M3 x 3 CNC Kitchen | 4.0 | 4 | 1.6 |
| M3 x 5 x 4 "Voron", both makers | 4.4 | 5 | 1.6 (ruthex gives 1.3) |
| M4 x 8.1 CNC Kitchen; ruthex | 5.7; 5.6 | 9.1 | 2.1 |
| M5 x 9.5 CNC Kitchen; ruthex | 6.5; 6.4 | 10.5 | 2.6 |

**Small bearings.** A spacer on the shaft must press only on the inner ring, and a shoulder in the housing only on the outer ring. Otherwise the bearing drags. The ranges for the housing are narrow, so a printed shoulder needs a test piece.

| Bearing | Bore x outside x width | Shaft spacer, outside diameter | Hole in the housing shoulder |
|---|---|---|---|
| 623 | 3 x 10 x 4 | 4.2-5.1 | 8.2-8.8 |
| 624 | 4 x 13 x 5 | 5.8-6.6 | 11.2, no spare room |
| 625 | 5 x 16 x 5 | 7.4-8.3 | 13.3-13.6 |
| 626 | 6 x 19 x 6 | 8.4-11 | 16.5-16.6 |
| 608 | 8 x 22 x 7 | 10-12 | 19.2-20 |

**Motion parts.** NEMA 17: 42.3 mm square, M3 threads 31 mm apart, 22 mm round step 2 mm high, 5 mm shaft; length and shaft differ by maker. LM8UU: 8 x 15 x 24. MGN9 rail: 9 wide, holes every 20; MGN12 rail: 12 wide, holes every 25; both take M3. Carriage threads are only 3 mm (MGN9) and 3.5 mm (MGN12) deep, so work out that screw's length exactly.

## Order of work in the CAD program
- **Layout before parts:** One sketch or skeleton holds every axis, centre distance, belt length and outer limit. Parts read from it, never from each other. Put each link's axis on its origin. (Team-4400-FRC-2023-CAD)
- **Bought parts are real models:** Place servos, bearings, boards, plugs, thick wires and every screw with its length. Cut the pockets from them. (NOVA2)
- **Solids, cuts, holes, edges:** Add solids first, then cuts, then holes with the hole tool. Fillets, chamfers and grooves last, each as a separate step. Cut a hollow part's inside again after adding a boss. (ZJUNlict Mechanics)
- **Rough versions side by side:** When it is unclear how to do the job, draw two to four simple ways before detailing one. One team drew an auger, a vacuum, a corer and a sliding plate to collect soil. (Science-Module)
- **One finished, then repeated:** Complete and check one tooth, slot, leg or joint, then pattern or mirror it. Save a repeated slot or hole group once. (Hexapod-Parker)
- **Mating shapes from one source:** Cut both halves from one shared sketch, loft or split body at zero gap. Add the clearance as one named last step. (Speedboat hull in FreeCAD)
- **One table of sizes:** Every shared size lives once in a table, with one clearance value per kind of fit. Resize there, never by scaling the shape, because that scales the clearances too. Screws, servo pockets and sensor clips keep their size. (Karibous-2022-Hardware)
- **Stable references:** Attach features to named planes and sketches, not to faces made by other features. Centre by symmetry, not by a typed half-width. (Master FreeCAD, video)
- **Counts are risky:** Changing a number of teeth, planets or copies breaks more than changing a length. Rebuild and check after each one. (Nick Widmann, video)
- **Fixed meeting points:** Agree where two parts meet (axis, face, hole pattern) before drawing either, and name those points. Each part can then change freely behind them, and several people can work at once. (PartUp)

## Fits and adjustment
Starting values for a test piece, as makers reported them. The gap is what they typed in, so confirm on the user's printer:

| Fit | Start with |
|---|---|
| Snap-fit box, wall gap | 0.2 mm (one PLA printer needed 0.5) |
| Locating pin | 0.25 mm |
| Hinge pin | 0.2 mm with a slight taper |
| Print-in-place gap, vertical | 0.3 mm |
| Cycloidal disc and pins | 0.1 mm (0.05 to 0.4 by printer) |

- **Test your own printer:** There is no universal clearance. In a Maker's Muse video the same gauge came free at 0.2 mm on one printer and at 0.4 to 0.5 mm on another. Print one coupon with every critical hole, pocket and screw first. (stewart-platform-6dof-3d-printed)
- **Ladder of sizes:** For a critical fit, print steps with the size written on each piece and choose by hand. (RobotArmEPQ)
- **Give each hole a job:** Loose, pivot, press once, or grip. One screw line often needs three different holes. (Slant 3D, video)
- **Drawn at zero is not advice:** Many files draw shaft and hole at the same size and leave the gap to the drill or printer. Always state the gap you add. (RC_WheelLeg)
- **Corners need more room:** Give square fits more clearance than round ones, because printed corners swell. (Lost In Tech, video)
- **Add up the chain:** List the sizes that set a gap. Report the worst case as well as the likely one. (Engineering Gone Wild, video)
- **Let a taper take the error:** A taper or a thin bending feature beats hunting for an exact gap. (NeedItMakeIt, video)
- **Plan the adjustment:** Use a slot, a split ring with one screw, or a stepped shim wherever a height, belt, chain, battery or gear mesh is set later. Slanted slots in two plates that lie on each other set angle and height with the same screws. (SCARA)
- **Small part for the critical size:** Put a critical fit, angle or bearing seat in a small insert or wedge. Another value then needs one small print. For a belt ratio, keep the hub and change only the wheel's outer size. (ZENITH-Z1)

## Joining parts
- **Screws clamp, shapes locate:** Let a step, tab, tongue, pin or key carry the force and set the position. Screws only keep the parts closed. (Cycloidal-Drive-Design)
- **Screw straight into plastic:** Fine for a joint opened rarely, with a tested pilot hole and four walls. In one PLA test M3 held 142 kg this way, 157 to 181 kg in good inserts and 39 kg in a cheap one. Use inserts or nuts for joints opened often. (CNC Kitchen, video)
- **Snaps:** The arm bends along the layers. Tune length first, then thickness. Round the root, chamfer the entry, leave room to bend. Use metal if the spring stays loaded, because plastic creeps. When the force is unknown, print a small family: one rover has five clip openings. (BoboBOT)
- **Dovetails:** Taper them so they tighten at the end, and give the hidden end extra room. (Robotont 3)
- **Lids:** A step inside the wall closes the seam and centres the lid. Bayonet if opened often, tapered push fit if rarely, corner magnets for very fast access. (Robossembler vacuum gripper)
- **Clamp round motors:** Use a saddle and cap, or a split ring that one screw closes. (mclaren-6wd-sumobot)
- **Same long screws through the stack:** Give slices of a round housing one ear pattern, so the same screws close them all. A gear stage is then added as a slice. (Dexter arm exoskeleton)
- **Tapped corner blocks:** Small square metal strips with tapped holes hold plates at a right angle, 8 x 8 mm for M3 and 10 x 10 mm for M4. Name them by hole distance. (gcs-gold-medal)
- **Replaceable bush:** Put a printed bush in a wearing pivot, so only the bush is changed. (rocker-bogie-rover)
- **Metal for loaded pins:** Printed pins and crank shafts broke. Use steel. For a light printed hinge pin, end it in a cone so it prints without support. (carpentopod-v43)
- **Hinge without hardware:** Make the pin tight in one part and free in the other. A square head in a square seat stops it turning. (aero-hand-open)
- **Seal one small box:** For wet robots put the electronics in one round sealed tube or pod with an O-ring lid, and let the outer hull flood. Test the seal on a short piece first. (RC submarine (trevor-longs-code))

## Joints and shafts
- **Hold both ends:** Horn on one side, bearing or pin on the other, so the motor only turns the joint and carries no load. A C-shaped bracket does it with one part; a servo without a rear shaft gets a clip-on cap with a pivot. Never hang a wheel or arm on a bare motor shaft. (SO-ARM100)
- **Sink the horn:** Cut the servo horn's shape into the link. The shape carries the torque and the screws only hold it. (citro)
- **Dead axle:** A wheel, blade or roller can turn on a fixed bolt that also ties two walls together. (ONYX)
- **One bearing size:** Use one bearing and one shaft size through the whole robot where possible. (wheelbot-bp)
- **Housing as the bearing seat:** A large motor or bearing can carry the joint itself: a 98.0 mm motor sits in a 98.1 mm hole in the hip plate, with no extra block. Check first that its maker allows side load. (rm-27wheel-leg)
- **Hard stops:** Separate, replaceable and far from the axis. A tab on a turning disc can be both stop and home position. (Six-Axis-Robot-Arm)
- **Tight holes in torque joints:** Loose bolt holes can cause more play than the belts. (How To Mechatronics, video)

## Arms and links
- **Balance the resting weight:** Let a spring, gas spring or counterweight hold the arm or leg, so the motor only moves it. (wheel_leg_robot)
- **Parallel bars:** They keep a tool, foot or claw level with one motor less. (chess_robot)
- **Size at the worst pose:** Calculate each joint at its own worst pose, and lighten the forearm before buying a bigger servo. In one arm 16.1 of 23.6 kg cm at the shoulder was the arm itself. (OmArTronics, video)
- **Line up the axes:** Offset axes only for a reason, such as folding the arm back beside its base. Any other offset makes the maths harder. (rover-arm)
- **Tube and knots:** For length use metal or carbon tube and print the joints. A new reach is a new tube. (Delta-Robot)
- **Same housing at both ends:** Put a plain piece between. A new length then changes one part. (ARX L5 arm)

## Shaping a printed part
- **Solid block first:** Start a bracket from a block and cut the clearances. Thin ribs copied from moulded parts are weaker and slower to print. Ribs belong in large thin shells and round joints. (humanoid_op_ros)
- **Every downward face:** List them and give each a slope, a bridge or a split. A roof over a moving part gets a peak. Draw a needed support as its own body. (Maker's Muse, video)
- **Split by layer direction:** Split a tall body into rings, and an L or U bracket loaded across its layers into flat plates. (LearnBot educational robot)
- **Split for the bed:** Cut at a joint or an existing wall, with keyed or dovetail edges, and tie the pieces with rods or profiles. (RomniBot)
- **Split by material:** Stiff plastic where load enters, light plastic for skin, soft plastic for bumpers and grip. (Havoc-F-v5)
- **Bone and skin:** An inner frame carries the load and a light shell gives the look. If the look is given, model the shell first. Hide clips and screws inside the seams. If weight or part count matters most, let one shell do both, with posts and motor seats inside. (Anthropomorphic Robot Hand and Arm (DeepMind))
- **Line width sets the wall:** Make walls and bending strips a multiple of the line width. (Contrive Design, video)
- **Flat plates into a frame:** Join flat plates with tabs, stand one plate on edge under another, or slide two plates into each other through half-depth notches. Fold or lift a thin edge to stiffen it. Draw laser-cut parts as sheets from the start, with the cutting outline ready. (3H-Robot)
- **Printed springs:** Print a zigzag or leaf on its side, so the layers run along the bend. Thin strips can replace pins for small turns. (spiky-lizard-robot)
- **Worn on the body:** Put a scan or simple limb model in the file first and build round it with a gap. Make the user's sizes the first parameters. Scale fingers only in length. (G-Exo)
- **Soft parts:** Draw the mould from the finished part, with the inside of an air chamber as a separate core. For a simple finger print one TPU piece with V notches and about 2 mm left as hinge. (wall-climbing-cad)

## Gears and drives
- **Centre distance removes play:** Calculate it from the pitch diameters and hold it with one part. Teeth never locate the gear. Herringbone teeth keep gears centred but do not remove play. (LazyGo_WRO2025)
- **Motor seat and bearing together:** Keep the motor seat and the shaft bearing in one part. Split bearing seats at the axle line for easy assembly. (LazyGo_WRO2025)
- **Remaining play:** Use a gear in two halves turned against each other, a spring that presses gears together, or a rope drive. (Anti-Backlash-Cycloidal-Actuator)
- **Start size:** Module 0.8 or more with a 0.4 mm nozzle. Check in code that the tooth counts can be assembled. (Tube Underdeveloped, video)
- **Choose the fixed member first:** Which gear stands still sets ratio and direction. Decide it before drawing the housing. (3D Printer Academy, video)
- **Cycloidal:** Draw the curve by script and check it in 2D. Set two discs opposite each other and put bearings on the output pins. (cycloidal_gearbox)
- **Fewer drive parts:** Cut the ring gear into the housing, or merge output gear and bracket. Keep the ring separate if it will wear. (OpenTorque-Actuator)
- **Check the hub first:** Printed D-shaped bores fail before the teeth. A square axle end or a sunk metal horn carries torque better. (Functional differential gear system)
- **Print a slice first:** Test a seal, a pin seat or gear teeth as a ring, half or lid before the full housing. (wall-climbing-cad)
- **Test in the real housing:** A gear test outside the housing hides binding. Turn it by hand through a full cycle before the motor goes in. (3D all, video)

## Chassis, wheels and legs
- **One hole grid:** Give the deck one hole pattern, matched to any bought frame system, and fit every bracket to it. (frindo)
- **Board carriers:** Give each circuit board its own small carrier or frame that comes out in one piece. (Autonomous-10th-Scale-RC-Car)
- **Invisible volumes:** Model sensor cones, hands, tools and the space swept by everything that steers. Look for overlap. (phoebot-cad)
- **Rocker rover:** Join left and right rocker with a bar across the body, so the body stays at the middle angle. (EQM_MARSROVER)
- **Tension and guidance:** Tracks, belts and cords need a tension slot or idler. Drive a wide slider at both ends, or it jams. (Universal Servo Driven Tank Tracks)
- **Feet that settle:** Hang a foot on a ball joint, so it lies flat on uneven ground or a wall. (Gecko-inspired climbing robots)
- **Wheels:** Rigid rim, separate tyre, one shared hub. Cast rubber needs T-shaped keys on the rim or a star key in the hub face. Printed wheels may not run true: Greenbotics went back to bought ones. (Combat_Robot_3lb)
- **One module, repeated:** Prove one leg, wheel or steering unit before copying it. (Akrobat - Six-legged robot)

## Grippers and hands

| Need | Mechanism |
|---|---|
| Hold one object, no centring | One moving finger against a fixed jaw |
| Both jaws move equally with one servo | Meshing sector gears |
| Jaw faces stay parallel | Parallel links |
| Even force over a long stroke, centred | Two racks and one pinion |
| Holds with the motor off | Worm gear |
| Centres round objects | Three links on one disc |
| Soft or odd shapes | Flexible ribbed fingers, tuned by the number and spacing of ribs |

- **Support the jaws:** Hold jaw pivots between two plates and model the end stop. A bought linear rail can take the side load. Without one, give a sliding jaw a long guide leg, or it tilts. (ST3215-Servo-Gripper)
- **Cords:** Give every cord a tensioner, lead it close to the joint axis, and hang it on a floating pulley so each finger stops when it touches. Small bearings at the bends cut the rubbing, and an hourglass groove centres a cord on its spool. (Forces-for-free hand (F3))
- **Fragile objects:** Put a known spring between servo and finger. (James Bruton, video)
- **One plug, many jaws:** Give all jaws, tools and links one shared flange, plug or geared base, and redraw only the end that does the work. Put the object size in the file name. (gcs-gold-medal)

## Files and reuse
- **Few kinds of parts:** Use one servo, one screw size and one bracket as often as possible. Make left and right the same or mirrored. Ask whether two parts could become one. (Hephaestus)
- **One motor-specific part:** Keep the motor's shape in one small bracket, so a new motor changes one part. (MSG-compliant-AI-stepper-gripper)
- **Names:** Joint, side, count, material and version. Cut length for tubes and spacers, so the file list is the cut list; module, teeth and bore for gears. Number in build order. Mark made or bought. (QBi_cad)
- **Rename inside the CAD program:** Files renamed outside it broke 33 links in one robot. (shawtyBot)
- **Keep old versions:** One line on why each changed and what it weighed. Freeze a full copy at each milestone. (Integrated-Joint-Actuator)
- **Jigs belong to the design:** Draw drill guides, alignment jigs and a stand that holds joints at zero together with the parts. (wolf-actuator)
- **Share so others can use it:** Give STEP or the source, a STEP of the whole assembly, and a licence. Test the download. (SigGear-product-docs)
- **Three pictures:** Show an assembly closed, pulled apart and cut through the joint. Keep a plain block twin of each moving link for fast collision checks. (Integrated-Cycloidal-Robotic-Actuator)

## Contest parts
247 of the designs come from contests. An outside source confirms the result of 84, and some of those are low places, so never call the whole set winners. Ask for the rule limits, what gets hit, and how fast it must be repaired between runs. Good teams hunt play in the model, not in software (KMIDS). They improve one module at a time and use one part left and right, so few spares cover the robot (NimbRo-OP2). They disagree on steering type and on gears or direct drive, so choose by weight, turning space and repair time.

