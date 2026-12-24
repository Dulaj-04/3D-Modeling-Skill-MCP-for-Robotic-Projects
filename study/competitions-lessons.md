# How competition robots are modelled: lessons from 247 designs

Every design is one row in `competitions.csv`, with its contest, result, source link, measured sizes and notes.
Two kinds of statement are kept apart in this file:

- **Team says**: written by the team in its own report, paper or project page. The link is in the `team_says_source` column.
- **My reading**: what Claude saw in the opened files. A good result never proves that one detail won the contest.

## What was studied (rounds 1 and 2, with the biggest projects reopened, finished 2026-12-24)

| | Count |
|---|---|
| Designs counted | 247 (89 from round 1, 158 new in round 2) |
| Whole robot rebuilt, pulled apart and cut open | 173 |
| Only one group of the robot (module) could be rebuilt that way | 14 |
| No assembled robot in the files, every own part drawn and measured | 60 |
| Simple, medium, complex | 65, 89, 93 |
| Result confirmed by an outside or official source | 84 |
| Result stated only by the team or maker | 21 |
| The team did well, but not proven for this exact version | 8 |
| No result found, not called a winner | 134 |
| Design files opened | 29,266 of 31,401 |
| Own parts (approximate) | 16,156, median 37 per design |
| Designs looked at and not counted | 193, reasons in `competitions-rejected.csv` |

By kind: Eurobot and Coupe de France 25, FIRST Robotics Competition 23, combat robots 23, WRO Future Engineers and other WRO 22, other wheeled contest robots 22, ABU, DD and China Robocon 20, sumo 20, RoboCupJunior 19, rovers and lunar diggers 19, RoboCup soccer 9, underwater 8, humanoid 6, micromouse 6, arms 4, drones 4, prosthetic hands and arms 4, rescue 3, RoboMaster 3, line followers 2, companion 1, modular 1, gripper 1, boat 1, walking 1.

Never say "247 winners". No design here is also in `github.csv` or `model-sites.csv` (checked by link on 2026-12-24). Designs whose CAD was made by an AI model were taken out (2 of the first 91 and 4 new ones).

**Strongest results in the set:** TIGERs Mannheim (RoboCup small size champion six years in a row), ZJUNlict (champion 2018 and 2019), NimbRo-OP2 (adult size champion 2017, 2018, 2019, 2022), SUSTAINA-OP (kid size champion 2022), AGH Kalman (University Rover Challenge winner 2024), Cabrillo ROV (MATE Pioneer class winner 2022), Greenbotics, Carltron and FoxRobotics (1st, 2nd and 3rd in WRO Future Engineers 2026), KMIDS GFM (2nd in 2025), Flame (2nd in 2024), Dtto (Hackaday Prize winner 2016), OpenBionics hand (2nd place 2015).

## The six habits that stand out

### 1. They model the problem, not only the robot
- **Seen in the files:** the playing field, game object or field structure is drawn to size in the same project. Examples: ECUST places its robot on a 12.1 m field, Team 9 at UBC checks its arm on the field, Red Hot Chili Bots model the climbing bars, the CARBOBOTS model maze tiles. VVS Ballers keep a cylinder of the size limit and put the robot inside it.
- **Team says:** Airborne started from a table of requirements. KMIDS TDF chose the parking move first, then the steering angle, then the chassis. Carltron placed the sensors first and let them shape the base.
- **How to use it:** first body in the assembly = the field, the object and the size limit as see-through solids.

### 2. They put stiffness in one place and softness in another
- **Seen:** TIGERs and ZJUNlict keep everything that must stay in line on one machined plate. Only the part that touches the ball can move.
- **Team says:** ZJUNlict put foam and 1.5 mm tape behind the ball roller, so it springs both ways. It catches balls at up to 8.5 m/s, before it was 3 m/s. Airborne split its lower plate in two halves on bearings and soft dampers, which also stopped the axle breaking off. REDOX lets its front and rear body twist by up to 30 degrees.
- **How to use it:** decide which face takes the hit, make that a soft or replaceable part, and keep the rest on one stiff plate.

### 3. They hunt play (loose movement) in the model, not in software
- **Team says:** Greenbotics changed to a metal differential because play made parking inexact. Carltron tilted and mirrored its gear teeth, and uses a ball differential. Flame removed steering play with tighter pins. Team CSS dropped four-wheel steering because the extra links added play. TIGERs removed the gears and put the wheel on the motor shaft. Immortals found that uneven gears were the main cause of poor driving.
- **Seen, and repeated in many of them:**
  - Pivot pins held on both sides: a lower plate with printed pins and an upper plate that closes them (both KMIDS cars).
  - Motor seat and axle bearing in the same printed part, so the gear distance cannot change (LazyGo).
  - Bearing seats split at the axle line, half in the chassis and half in the cover (Greenbotics, StormsNGR).
  - Herringbone teeth on printed gears, which centre themselves (NimbRo-OP2, both chaBots cars, Carltron).
- **Careful:** chaBots point out that herringbone teeth do not remove play. Only the right centre distance does.

### 4. They work in modules and improve one at a time
- **Seen:** TIGERs number each part by group (plates, wheels, dribbler, kicker) and save the whole robot once a year. Over six seasons the layout stays and one module changes. Cerbotics write year, part, mechanism and piece in the number (4400-23-P-0418).
- **Team says:** Team CSS: a wrong layout gets a clean sheet, a right layout only gets changes. Airborne uses more than 30 different small parts so that one can be redrawn alone. The Dextra hand is one finger module, repeated.
- **Seen:** 35 of the 91 in round 1 keep several versions of parts or robots.

### 5. They design for repair and for building it twice
- **Team says:** on NimbRo-OP2 leg parts are mirror copies, so two spare parts can repair a whole leg. FranRobots glue the nuts into T joints so nobody loses them between runs. BUBBLEGUM's soft fingers are separate pieces under one cap.
- **Seen:** the assembly tools are modelled too: motor height jigs and a roller mould (UBC Thunderbots), a drill guide and a wheel alignment tool (TerraForces), a guide for drilling round tube and a bench stand for one arm joint (UBC Snowbots). The Typhon drone locks four arms with one small key, so one broken arm is changed alone.

### 6. They let one part do two jobs
- **Seen:** circuit board as chassis (HyperLine, the 2013 soccer robot), outer shell as frame (NimbRo, igus humanoid), motor holder that is also the finger base (Dextra), carrying handle that holds the sensors (IITA), gears hidden inside the wheel (Immortals).
- **Team says:** HyperLine use the board as chassis to save layers and keep the weight low. NimbRo print the shell with ribs and make walls thicker only where needed.

## Modelling style: how the files are built

| Technique | Who does it | Why it helps (my reading) |
|---|---|---|
| Tidy tree: base shape, cuts, patterns, holes by the hole tool, fillets and chamfers last | ZJUNlict | Sizes can be changed late without errors |
| One layout sketch with all axle positions and the belt length | Cerbotics | Pulleys, belt and holes always agree |
| One file with all sizes, the rest follows it | Karibous (FreeCAD) | One change updates the robot |
| Reference axis in every turning part, joined on that axis | 2022 delivery robot | Moving parts can be turned on screen |
| Repeated slot or tab joint saved once and reused | MASLAB 2014 team 17, Rescue 2012 | Every joint has the same fit |
| Plates drawn as sheet metal from the start | Red Hot Chili Bots, Sabercat, delivery robot | The flat cutting file is always ready |
| Flat parts laid out on the sheet inside the CAD | 2.12 robot | Shows that all parts fit on one plate |
| Object size in the jaw file name, all jaws from one geared base | GCS robot, mobile gripper | A new object needs one new part |
| Plain block twin of each arm link for collision checks | McGill rover, igus humanoid, SUSTAINA-OP | Fast motion checks |
| Number of copies written in the file name | LazyGo, KMIDS, CyberrCore, Cerbotics | Nothing is forgotten when printing |
| Real circuit board placed in the assembly | Immortals, Rescue 2013 | The holder fits the first time |
| Drawn size compared with built size | HyperLine: 147.32 mm drawn, 147.24 mm built | Shows how far to trust the print |

SolidWorks is the most used program (files or notes in at least 39 of the 91 in round 1), then FreeCAD (at least 8) and Fusion (at least 4). For many others the program is not known, because only STEP or STL files are shared.

## Joints and fits worth copying
- **Plate to plate at a right angle:** tab, slot and trapped nut in one flat cut (MASLAB), or a small block with threads in two directions (RONIN).
- **Tube frame corner:** printed plug inside the tube ends, 4 mm carbon plate above and below (ECUST).
- **Height or angle that must be adjusted:** split ring with one screw (EVA-RT), clamp sliding on two rods (Glitch), one hinge screw (FoxRobotics).
- **Rubber tyre on a printed rim:** T-shaped keys or pins that the cast rubber flows around (RONIN, EVA-RT), or a rim in two halves that clamps the tyre (Carltron).
- **Soft finger:** one print in very soft TPU with five V notches, 2 mm left as hinge, one cable (Karibous).
- **Holes the files use most:** 3.0, 3.2 and 3.3 mm for M3 passage, 2.5 mm where the M3 screw cuts its own thread. FoxRobotics state 0.10 mm play for printed gears.

## Material choices the teams explain
- REDOX: ABS bent too much in the chassis, PLA was fine for trials but not in heat, ASA for the final robot.
- ANTi (5th in the world): for very small gears resin broke on impact and PETG was not exact enough, so they used ABS.
- Carltron (2nd): carbon-filled PETG for gears, PLA for the rest.
- K1D: the printed body of the year before was replaced by folded metal.
- chaBots NERV went from a printed to a carbon chassis for stiffness.

## Where good teams disagree
- **Steering:** Greenbotics (1st in 2026) went from parallel to Ackermann because the tyres slipped. Flame (2nd in 2024) went the other way in a later season, because it turns tighter and their car weighs only 0.8 kg. HyperLine (5th) also uses parallel. So weight and turning radius decide, not a fixed rule.
- **Gears or direct drive:** TIGERs dropped gears for exact control and accept shorter battery life. Immortals kept gears inside the wheel.
- **Own or bought wheels:** Greenbotics gave up printed wheels because bought ones ran truer.
- **Many small parts or one body:** Airborne uses over 70 pieces, CyberrCore and KMIDS TDF print one main body.

## What round 2 added (my reading, from the cut-open and pulled-apart views)

### Numbers from the rebuilt assemblies
| Room between a round part and its hole | Pairs measured | Seen in how many designs | What it is mostly used for |
|---|---|---|---|
| 0 to 0.02 mm | 24,500 | 146 | bearings in seats, pins, bolts drawn at full size |
| 0.03 to 0.1 mm | 4,617 | 72 | bearings on shafts, turning rings |
| 0.11 to 0.3 mm | 8,901 | 94 | printed holes, clamps around motors |
| 0.31 to 0.6 mm | 3,558 | 85 | screws in passage holes |
| over 0.6 mm, up to 1.5 mm | 2,831 | 86 | loose holes that are lined up by hand |

Many designs draw bolt and hole at the same size and leave the gap to the drill or printer. So 0 mm in a file is not advice to print it that way.
Hole sizes used by the most designs: 3 mm (186), 4 mm (169), 5 mm (164), 3.2 mm (162), 2 mm (160), 6 mm (151), 2.5 mm (136), 3.3 mm (135), 3.5 mm (122), 10 mm (115). The typical wall is 3.2 mm (middle value).

### Joints and shafts
- **Support both ends.** Servo horn on one side, 16 mm bearing on the other (me134 hexapod). Wheel shaft in its own two bearings with a coupler to the motor (ME218b robot), so the motor carries no load.
- **One bearing size everywhere.** FRC robots use half inch hex shafts in 28.54 to 28.58 mm hex bearings for wheels, arms and rollers alike (Ri3D 2025, 12VoltBolt, Nighthawk).
- **Dead axle.** Weapon or wheel turns on a fixed bolt, which also ties the two walls together (lemixeur, PaltuBot, ONYX).
- **Thrust bearing under a lead screw nut**, so the motor shaft is not pushed (UBC Snowbots).
- **Large thin ring bearings for turrets**, clamped by ring plates and located by 2 mm steel pins (ZSTU sentry), or a printed ring carried by many small rollers (UH combat robot).
- **Nylon bush and washer** are enough for a light leg joint (3508DOG).
- **Rocker rover:** one bar across the body and two rods with ball ends keep the body level (ISRO rover, Aries Leapone).

### Drive
- **Heavy motors near the body.** RoboMaster wheel legs and Robocon dogs put the motors at the hip and bring power down by chain or link.
- **Motor as hub.** The antweight blade sits right on the outrunner motor (43.7 in 43.7 mm), no belt and no shaft.
- **Adapt, do not redraw.** Keep the bought gearbox and change only its side plate to hold a third motor or its bearings (751, 4461).
- **One steered wheel module, copied four times** (JNU, br_sim, Nighthawk).

### Structure
- **One bent channel as frame, wheel guard and gearbox plate** (4461).
- **Same plate and same corner block on every floor** (Karibous 2022, carried over to 2023).
- **Tubes and knots:** bought tubes cut to a few equal lengths, one printed corner piece used many times (OmniRotor uses it 12 times).
- **Ballast is a part.** Sumo builders draw lead or steel blocks shaped to the free room near the floor (UltiBot, Sami, LHDLT).
- **Large rings** are split in curved pieces with ends that fit (Ares 2024). Splitting one body to get lid and box keeps the edges equal (MuddSub).
- **Side panels on corner magnets** when the inside must be reached fast (Eurobot 2026 robot).

### Keeping order in the files
- **Names that work:** part, group, robot (Rover6CAD); place and view (CISS ROV); year, team, part or assembly (841); material and thickness first (8009DOG); numbered in build order (f1 to F7, IRC 2026).
- **Master sketch per mechanism** that drives all plates (4400).
- **Date in the file name of what was sent to the maker** (blomfelt, Xelerators).
- **What goes wrong:** files renamed outside the CAD program broke 33 links in one robot (shawtyBot). Names such as "Part2" make a big model unreadable (Cynisca, Glendale).
- **Light copies of heavy parts:** a simple solid in place of the bought swerve module (Ri3D), plain outline boxes for boards (Rover6CAD), a simplified assembly for simulation (McMaster rover).

### Testing before building
- Bearing test block, spring test and axle gauge printed first (WapolBot, FIPATECH, Redox, Karibous 2014). Print files numbered so the fit test comes first (ENCS4380 team).
- Finger printed in three lengths, choice made at the table (Ensmasteel).
- Five full concepts drawn before one is chosen, with the ring the weapon sweeps drawn in (Combat Flipper).
- Leg lengths found with plain bars first, shape added after (THE-DOG).
- Frame shape found with a strength program, then redrawn as a simple plate (Lunabotics 2022).

### Seen when the biggest projects were opened completely
- **Draw your own jigs.** Height setters from 18 to 28 mm in 2 mm steps, countersink jigs, coil winding and casting moulds are parts in the same project (UBC Thunderbots).
- **One plug and socket for all arm links.** A 34.95 mm neck in a 35.0 mm hole on every link lets three arms share their grippers (NEXUS).
- **One quick-lock base, many fingers.** Wire cutter, hex key, needle nose and pipe fingers all fit the same base and tool rack (UBC Snowbots arm).
- **Finger and gear in one part.** More than 30 gripper fingers with the gear cut into the root, each saved with its module, tooth count and target size in the name (gcs-gold-medal).
- **Square tapped blocks as corner joints.** 8 x 8 mm strips for M3 and 10 x 10 mm for M4, named by hole distance, hold plates at right angles in Chinese contest robots (gcs-gold-medal, ZSTU sentry).
- **Small fit test block first.** Cubes with 7 and 7.65 mm holes are drawn and printed before the real part (UBC Snowbots arm).
- **Hip plate on the motor's outer ring.** 98.0 mm motor in a 98.1 mm hole, so the motor housing itself is the bearing seat of the leg (rm-27wheel-leg).
- **Hex bearings straight in the tube.** 28.54 mm bearings in 28.57 mm holes in tubes and gussets save a bearing block (841).
- **Keep a copy without mates.** A heavy drive frame is saved once with and once without its mates, so the full robot still opens fast (Archangel).
- **Several ways to do one job, side by side.** Auger, vacuum, corer and sliding plate were all drawn before the soil collector was chosen (UBC Snowbots science module).
- **Spacers named by thickness, plates by size, tubes by length.** The file list is then the cut list (Hill School, ABU 2022 IIT Jodhpur, Nighthawk).
- **Model the course.** Tunnel, wall, balls or game boxes in the same project show early whether the robot fits (me134, 9088, 841).

## Checklist for our own parts, taken from this study
1. Draw the field, the object and the size limit first.
2. Place sensors and bought parts before the chassis.
3. List every place with play. Hold each pivot on both sides.
4. Keep the motor and the shaft it drives in one part.
5. Mark the face that takes the hit and make it soft or replaceable.
6. Split into modules, and number parts by module.
7. Use one part for left and right where possible.
8. Draw the jig or drill guide together with the part.
9. Print a small fit sample before the big part.
10. Keep every old version, and write down why it changed.
11. Hold every loaded shaft at both ends. The motor only turns it.
12. Draw ballast, armour and transport locks as parts.
13. Set the material on every part, so the weight limit can be read from the model.
14. Rename and move files only inside the CAD program.

## Limits, so nobody overstates this
- 60 designs have no assembled robot in their files, and 14 only one group. For these the whole robot was not seen.
- In some rebuilt robots parts are missing, because bought parts were not uploaded. The number is in the `study_depth` column.
- An earlier version of this study read at most 700 files per project and stopped on a time limit. That left files unopened in 26 of the biggest projects. Those 26 were opened again completely, with no cap. No file is closed because of the cap or the clock any more, except where the table says that the reader stopped.
- 31,401 design files are in the 247 projects. 29,266 were opened (93%) and 2,135 were not:

| Why a file stayed closed | Files |
|---|---|
| saved without a readable shape | 1,091 |
| game field or electronics library | 782 |
| simulation file | 151 |
| damaged or unsupported file | 66 |
| only a pointer in the repo (LFS) | 43 |
| reader stopped | 2 |

- "Saved without a readable shape" means that the SolidWorks file holds no picture of its solid. Many of these parts were still seen, because the assembly that uses them holds their shape.
- Old versions and near copies were opened too. A shape that comes back with the same size and volume is counted once. The `files_not_opened` column gives the reasons for each design.
- The picture sheets show every own part, except the 3 smallest of one project. In very big projects many of the smallest ones are screws, spacers and pieces of bought boards.
- Fits are measured on what is drawn. They are not proof of what works in a print.
- Part counts are approximate and can include bought parts whose names do not show it.
- A few rows hold robots from the same team in different years. Each is a different design, but not a different team.
- 134 of 247 have no result that could be found. Small events and school contests rarely publish one.
- 19 of 247 are WRO Future Engineers cars (21 of 91 before), because that contest makes teams publish their files.
- Autodesk Inventor (4,082 files), Fusion (127) and CATIA (374) source files could not be opened, only their STEP or STL copies. They are not in the 31,401 above.
- Nothing was printed, built or strength tested.
- 146 designs state no licence and 5 do not allow commercial use. Learn from them, but do not copy the files or publish the picture sheets.
- Do not count the robots of the earlier 15-robot study on top.

## Files
- `competitions.csv`, `competitions-rejected.csv`
- `competitions-contact-sheets.zip`: whole, pulled-apart and cut views and all parts per design. Private, for checking only
- `competitions-scripts/`: scripts and raw notes
