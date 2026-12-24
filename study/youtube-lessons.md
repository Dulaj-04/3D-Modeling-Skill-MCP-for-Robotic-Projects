# How good modelers think: lessons from 200 YouTube videos

Every video is one row in `youtube.csv`, with its link, how it was studied, the techniques, the reasons and one rule for our own work. Names in brackets are the channels a lesson came from.

## What was studied

| | Count |
|---|---|
| Videos counted | 200 |
| Full transcript read from start to end | 191 |
| Of these, 20 frames looked at as well | 70 |
| No speech: 20 frames spread over the video looked at | 9 |
| Different channels | 123 |
| Videos looked at and not counted | 107, reasons in `youtube-rejected.csv` |

Videos that only teach which button to press were left out. The playlist named in the request (CADelics six-axis arm) is fully included, all 9 of 9 videos.

| Subject (rough grouping) | Videos |
|---|---|
| Gears and reducers | 35 |
| Mobile and walking robots | 34 |
| Snaps, hinges, lids and part joining | 32 |
| Robot arms | 30 |
| Fits, screws and threads | 16 |
| Shapes and strength for printing | 16 |
| Model structure and planning | 13 |
| Machines, enclosures and other | 12 |
| Grippers and hands | 12 |

| Program | Videos |
|---|---|
| Not named, or not tied to one program | 83 |
| Fusion | 55 |
| SolidWorks | 32 |
| Onshape | 13 |
| FreeCAD | 6 |
| Other (Alibre, Blender, Tinkercad and so on) | 6 |
| Two programs | 3 |
| Creo | 2 |

## Ten habits that keep coming back

My reading of the whole set. The names are examples, not a full count.

1. **Layout before parts.** Good modelers fix joint axes, centre distances and outer limits first, in one sketch, skeleton or set of plain blocks. Parts read from that layout and never from each other. (Forge Product Development, Creo Parametric, Wintergatan, NXREV, The Skyline Spartabots, PyottDesign)
2. **Bought parts go in first.** The real board, bearing, motor or reducer is placed, then the printed part is drawn round it. (FLA Labs, Mishin Machine, curv lab, Ozone Robotics)
3. **One finished feature, then a pattern.** One foot, one blade, one groove or one joint is completed and then repeated. (CADelics, Joko Engineering, RoTechnic, Skyentific)
4. **Mating shapes come from the same source.** Both halves are cut with one shared sketch or surface at zero gap, and the clearance is added as one last named step. (Maker's Muse, MangoJelly Solutions, Adafruit, adam james)
5. **Orientation is chosen before the shape.** The direction of layers decides which snap, hinge, bracket or thread is possible. (Slant 3D, AlexGyver, Christoph Laim, Contrive Design)
6. **Every pivot and shaft is held on both sides,** with two bearings, not one and not three. (James Bruton, ProtoDane, Kevin Wood, Wolfpack team)
7. **The uncertain region is printed alone.** Only the socket, bearing seat or gear pair is printed before the full part. (Engineering Gone Wild, FarmCraft101, Aladdin's Lab, Adam Beedle, The Next Layer)
8. **Assembly is a design step.** They go through the build order in the model: can this part still slide in, can the driver reach the screw? (Garage Engineering, James Bruton, Jeremy Fielding, Marius Hornberger, Anthrobotics)
9. **The model is stressed on purpose.** Main sizes are changed by about 20% both ways to see what breaks. (Engineering Gone Wild, Ex Machina Engineering, Nick Widmann)
10. **Cosmetic edges and grooves come last.** (CADelics, Deltahedra, Joko Engineering)

## Lessons by theme

### 1. Structure of the model
- Put main sizes into named sketches and planes. Do not attach a feature to a face made by another feature, because face numbers shift when something is added. This matters most when code or an agent edits the model. (Engineering Maths, Master FreeCAD, Deltahedra)
- Centre by symmetry, not by a typed half-width. (Deltahedra)
- Changing a **count** (teeth, planets, copies) is riskier than changing a length. Rebuild and check after each count change. (Nick Widmann)
- Put formulas in the size table, not inside sketches, and mark which values are calculated. (Adventures in creation)
- Keep parts that touch in one file and unrelated parts apart, joined in an assembly. (The Next Layer, smanrobotics)
- Add all solids first and cut holes last, so nothing added later can block a hole. (Victor K)
- When a boss is added to a pipe or housing, cut the inner passage again afterwards. (FarmCraft101)
- If a pattern of a feature fails, pattern the whole body. Keep profiles from meeting at a point. Add fillets last and as a separate try. (Joko Engineering, Deltahedra)
- To copy a pocket from an existing licensed part: make a block, subtract the part, and the empty space becomes a solid that can be moved and used as a cutter. (Maker's Muse)

### 2. Fits and clearance
- There is no universal clearance. The same gauge came free at 0.2 mm on one printer and only at 0.4 to 0.5 mm on another. (Maker's Muse)
- Give square and straight-sided fits more room than round ones, because printed corners swell. (Lost In Tech)
- Add up the chain of sizes that sets a gap. Every part can pass and the assembly can still fail. Report the worst case as well as the likely case. (Engineering Gone Wild)
- Give each hole a job word: loose, screw, press once, or grip often. Then pick plain, pointed, ribbed or finned. (Slant 3D)
- Let a thin bending feature or a taper take up the error instead of hunting for the exact gap. (Slant 3D, AlexGyver, NeedItMakeIt)
- Scale the size table, never the finished mesh, because scaling also scales the clearances. (Matt Denton, Engineezy)

| Fit, as the maker reported it | Value | Source |
|---|---|---|
| Snap-fit box, wall gap | 0.2 mm | Adafruit, Hyper Makes |
| Snap box, one PLA printer | 0.5 mm | adam james |
| Tapered dovetail | 0.04 mm gap, 0.5 to 1 degree | NeedItMakeIt |
| Slide joint | about 0.5 mm total width change over its length | Send to Print |
| Locating pin | 0.25 mm, up to 0.5 mm | Slant 3D |
| Hinge pin with taper | about 0.2 mm, 2 degree taper, 0.1 mm relief ring | NeedItMakeIt |
| Print-in-place latch | 0.3 mm above and below the support block | Slant 3D |
| Cycloidal disc and pins | about 0.1 mm, 0.05 to 0.4 mm by printer | Howey |
| Insert for a tool | 0.5 to 1 mm | Maker's Muse |

These are starting values for a test print. They are not rules.

### 3. Joining parts
- **Snaps:** the arm must bend along the layers. Tune by length first, then thickness, because thickness acts with the third power. Leave empty room for the bend, round the root, and chamfer the entry edge. (Slant 3D, Amy Makes Stuff, SolidWorks With Aryan Fallahi)
- **Snap force:** ask whether the spring is loaded never, briefly or always. Plastic creeps when it stays bent, so use metal when the load is constant. (Amy Makes Stuff)
- **Dovetails:** taper them so they tighten at the end, stop them before the visible face, and give the hidden end extra room. (Send to Print, NeedItMakeIt)
- **Lids:** bayonet for a lid opened often, tapered push fit for one opened rarely. (Slant 3D)
- **Glue joints:** one path with one entry and one visible exit. (Slant 3D)
- **Alignment:** screws clamp, they do not align. Add a step, pin or key. (Clough42, tarkka)
- **Long parts:** a joint that pulls itself tight beats one that needs an exact gap. (Slant 3D)

### 4. Screws and threads in plastic
- Add walls round the insert, not infill. In one test the plug of plastic round the insert tore out, not the insert itself. (Made with Layers)
- M3 pull-out in PLA, one test: 181 kg and 157 kg for good inserts, 142 kg for a screw cut straight into a 2.7 mm hole, 39 kg for a cheap insert with straight knurls only. (CNC Kitchen)
- A screw straight into plastic is fine for joints opened rarely. Use screws made for plastic, a tested pilot hole and four walls. Ordinary machine screws had almost no safety margin in one test. (CNC Kitchen, Lost In Tech)
- The hole prints smaller than drawn. Print a strip with 0.1 mm steps and gauge it with a drill. (CNC Kitchen)
- Give one screw line three different holes: pass, pivot and grip. (Model FACTORY)
- Drive the counterbore from the clamped thickness, and keep one or two screw lengths in the whole design. (Pipeline Design)

### 5. Shapes for 3D printing
- Start a bracket from a solid block and cut the clearances. Thin ribs copied from moulded parts are weaker and slower to print. (Slant 3D, Alexandre Chappel)
- Name the bed face, then list every downward face and give each one a slope, a bridge or a split. (Maker's Muse)
- Any roof over a moving part gets a peak. Any needed support is drawn as its own body with a set gap. (Slant 3D)
- Make wall and flexure thickness a multiple of the line width. (Contrive Design, Stephen Duke)
- Split an L or U bracket that is loaded across layers into flat plates. (ProtoDane)
- If no flat side gives the right layer direction, print the part on its corner with a modelled support. (Clough42)
- Thin pins: reach down into the base, chamfer the root and use less cooling. One maker measured 26.6 N before and 36.2 N after. (NeedItMakeIt)

### 6. Gears and reducers
- Centre distance is calculated from pitch diameters and held by one part or by plates tied together. Teeth must never locate the gear. (Let's Print, curv lab, Food For Robots)
- For printed gears start at module 0.8 or more with a 0.4 mm nozzle. (Tube Underdeveloped)
- Test tooth-count rules in code before drawing. Some sets cannot be assembled. (Christopher's Factory)
- Draw one lobe or tooth from the formula, check the 2D curve, then pattern and extrude. (RoTechnic)
- Decide which member is held still before drawing the housing. It changes ratio and direction. (3D Printer Academy)
- Test gears inside the final housing. A test outside can hide binding. (3D all)
- Check a full turn for positions where links line up. (Mishin Machine)
- Which reducer to start with: a two-stage belt for small joints, a cycloidal for printed strength. In one same-size comparison the cycloidal took about 21.5 Nm before deforming, while the printed harmonic cup cracked until its wall was made thicker. (How To Mechatronics)
- Check the hub before the teeth. Plastic D-shaped bores fail first. (Maker's Muse)

### 7. Robot arms and grippers
- Size each joint at its own worst pose, and lighten the forearm before buying a bigger servo. In one six-axis servo arm 16.1 of 23.6 kg cm at the shoulder was the arm itself. (OmArTronics)
- Line up axes on purpose. A 7 mm offset in one arm made the maths harder and gained nothing. (Skyentific)
- Slop grows with reach: 0.1 degree is about 3.5 mm at 2 m. (Plain Robotics)
- Tight holes in bolted joints that carry turning force. Loose bolt holes caused more play than the belts in one arm. (How To Mechatronics)
- Place bearing balls as wide as possible under a turning base and keep the centre free for cables. (WhippetInTech)
- Bend joints take belts with a real tensioner. Roll joints take an in-line shaft on two bearings. (DIY Engineers)
- Plan the cable path through the joint axis with a hard stop. A joint that turns less than one full circle needs no slip ring. (Munro Live, Mahdi Designs)
- Link: start from the two joint centres and work outward. (CADelics)
- Gripper: draw the parallelogram first, support pivots on both sides, sync the jaws with one rack or gear pair, model the end stop. (Macshay Creations)
- For fragile objects put a known spring between servo and finger. (James Bruton)
- A single moving finger against a fixed jaw is enough unless the object must be centred. (Brogan M. Pratt)

### 8. Mobile robots and machines
- Never hang a wheel on a bare motor shaft. (snarkyboojum, element14 presents)
- Model the space swept by everything that steers, and the invisible volumes too: sensor cones, ball path, hands and tools. (snarkyboojum, FUN Robotics Network)
- Choose the resting pose so that gravity passes close to the joints. (James Bruton)
- Mirror left and right parts when stiffness matters. Identical parts are not always symmetrical in use. (Aaed Musa)
- Make the part that breaks first small and quick to swap. (curv lab, Brogan M. Pratt)
- Drive a wide slider at both ends, or it jams. (Engineezy)
- Prove one unit before copying it eight or fourteen times. (James Bruton, Engineezy)
- Trace one contact point through a full cycle before building a walking machine. One wave drive looked like it walked and did not. (James Bruton)

### 9. Checks that caught real mistakes
- An AI agent's own audit passed all 33 parts of an arm. One part had a loose section, seen only in the slicer. So check that every part is one connected solid, and look at it. (Roborear)
- Compare the modelled weight with the scale: 1,284 g against 1,283 g in one arm. (OmArTronics)
- Measure one real thing against the calculation. A beam predicted at 10 Hz measured 4.2 Hz until chain and cable stretch was included. (smanrobotics)
- Overlay the scan or photo as the last check of a copied part. (My Engineering)
- Repeat the assembly order after every late change. A late dovetail could not be slid in any more. (Garage Engineering)
- Test repeated use, not only peak load. One wave gearbox slipped after about 600 cycles. (3DprintedLife)

## Where to put things, and why

From the videos whose frames were looked at. The last column says who gives the reason and where it can be seen. The times are the frames looked at, not when the maker says it.

### Holes and screws
| What | Put it | Because | Otherwise | Whose reason, and where to see it |
|---|---|---|---|---|
| Lid screws of a box | In the four corners, in round posts that melt into both walls. The lip of the lid steps inward round each post | The corner is the stiffest place and uses room the board cannot use | A post standing alone snaps off, and a straight lip runs into the screws | Posts joined to the wall: maker. Corner and lip: reading. FLA Labs IQBCHTy2dm4 6:08, 8:12 |
| Closing screws of a round gear housing | Outside the gear ring: in the free corners of a square body, or in small round ears spaced round the edge | The inside belongs to the teeth, and screws all round press the joint evenly | Screws run into the gears, or the housing opens on the side without a screw | Reading. Tube Underdeveloped hy_yNS0X1nk 7:28; Mishin Machine WMgny-yDjvs 3:55; R.Botic v3g2VdduawI 0:22 |
| Two jobs on one round face | Two separate circles: the outer one closes the housing, the inner one carries the motor or the output | Each can be opened without the other, and the wide circle takes the tipping force | Changing the motor means opening the gearbox | Motor on its own mount: maker. Two circles: reading. Stuff Gets Made us8fyV54n0g 3:41 |
| Motor mount ring | Leave it open on one side, like a C | The cable and the screwdriver need a way in | The cable is pinched, or a screw cannot be turned | Reading. Stuff Gets Made us8fyV54n0g 3:31 |
| Set screw on a pulley or hub | In a plain collar beside the teeth, pointing straight at the shaft centre, with thread through the full wall | It must reach the shaft and must not touch the belt | It damages teeth, or presses beside the shaft and slips | Screw must reach the bore: maker. Collar: reading. BKCad 4Luh5_cU83M 8:27, 9:22 |
| Mounting ear on a box | Low on the wall, widened back into it by a slope, with a few extra millimetres round the hole | The slope prints without support and leads the pull into the wall; the thick ring stops break-out | The ear cracks off under vibration | Maker. Slant 3D lGnpz8q4STw 4:24 |
| Screws into the edge of wood | Well in from the edge. The maker moved them from 10 to 17.5 mm | A screw wedges the wood apart | The timber splits, which happened at 10 mm | Maker. Kody Rogers C5PMA0Irozk 13:43 (rail) |
| Screws of a rail or slider channel | On the centre line of the channel floor, one near each end, heads sunk | The slider can pass over them, and the wide spacing stops the rail from turning | The slider hits a head, or the rail swings round one screw | Reading. Kody Rogers C5PMA0Irozk 14:40 |
| Screws in a hinge leaf | Near the outer corners, staggered, away from the barrel | A screwdriver needs room beside the barrel, and staggered holes do not line up as a tear line | The barrel blocks the tool, or the leaf splits along the holes | Reading. PlasmaDave 3Jdw21jITcc 0:32, 8:38 |
| Screws that hold a tray on an arm | Two rows along both edges of the arm, in cone-shaped posts | Width stops the tray from rocking, and a cone spreads the pull at its foot | One middle row lets it tip sideways | Reading. Teaching Tech yP7_qZ_Mi78 2:32, 16:10 |
| Output holes in a cycloidal disc | On one circle about halfway between the bearing hole and the lobes | Solid material stays on both sides of every hole | Thin bridges break at the lobes or at the bearing seat | Reading. Howey HDVCgaDknyM 2:08, 2:28 |
| Locating pegs between two blocks | Four near the corners, moved in from the edge by about two peg widths | Far apart they fix the angle well; moved in they keep a wall | The parts twist, or the edge breaks out | Reading. Slant 3D djm5tCFn9S0 0:20 |
| Hole that prints sideways | Give it a pointed roof (diamond or teardrop), or cut a tall slot so only the side walls hold the thread | The round roof has nothing below it and sags | The hole comes out ragged and too tight on top | Maker. Slant 3D djm5tCFn9S0 0:52, sza8wg5FIxQ 5:41; Maker's Muse KBkqJZ9JPc8 10:08 |
| Screws, slot and finger opening of a sliding latch | Screws at the two ends of the plate, finger opening in the middle, springs behind the bolt and even on both sides of the centre line | Ends hold best against prying, and an even push keeps the bolt straight | The bolt tilts and jams | Reading. Slant 3D 4wRKmcWXEkw 1:41, 6:22 |

### Corners
| What | Put it | Because | Otherwise | Whose reason, and where to see it |
|---|---|---|---|---|
| Corner bracket between two rails | One solid block with sockets that wrap the rails, outer corner cut flat | Force runs through the block, and there is no row of screw holes across the bend | A thin L opens up, or tears along the screws | Maker. Slant 3D NLeTvSaPJIs 5:50 |
| Root of a clip | Let the wall rise to the clip in a wide triangle, so the clip grows out of a slope | The bending is strongest at the root | The clip snaps off at the inside corner | Maker. Slant 3D _y8Yvu1FQIE 1:45 |
| Corners of a shelled box | Round the outside and the inside from the same centre | The wall keeps one thickness round the bend | The wall gets thin or thick exactly in the corner | Reading. Adafruit VVmOtM60VWw 5:50 |
| Corners of a dovetail | Round them a little (about 0.3 mm inside the socket and 0.5 mm outside), and let only the slanted faces touch | A printed sharp corner bulges and touches first | It binds before the faces that hold are in contact | Maker. Send to Print 7WBL0AVpwrg 3:24; Maker's Muse KBkqJZ9JPc8 12:07 |
| Edge on the print bed | Small chamfer, about 0.5 mm | The first layer spreads a little | The part does not sit flat in its neighbour | Maker. Maker's Muse KBkqJZ9JPc8 9:29 |
| Tab that sticks out of a wall | Start a 45 degree slope from the wall below it | It prints without support and works as a gusset | The underside sags and the tab breaks at the wall | No support: maker. Gusset: reading. Maker's Muse SBHHwid7DWM (tab example) |
| Meeting of a tube and its flange | Widen the tube smoothly into the flange | The bending passes from the round body into the plate over a longer distance | It cracks round the foot of the tube | Reading. Garage Engineering LEkQY2H6_vs 1:01, 5:58 |

### Joints and snaps
| What | Put it | Because | Otherwise | Whose reason, and where to see it |
|---|---|---|---|---|
| Snap nub on a box lid | In the middle of a long straight wall, just under the rim, about half the wall long | The wall bends most there | Near a corner the wall does not give, so the nub shears | Size: maker. Place: reading. Adafruit VVmOtM60VWw 9:17 |
| Spring part of a snap | Behind a slot, inside the outline of the part, with empty room for its full travel | It needs somewhere to bend into, and inside it cannot be knocked off | It is pressed solid and breaks | Free room: maker. Inside the outline: reading. Maker's Muse FzCm1iTf8PA 7:18; Slant 3D rsfZgT3ZEI8 |
| Dovetail across a part | In the middle of the face, about a third of the width, with solid material on both sides | The socket is pushed open sideways | Thin socket walls split | Reading. Send to Print 7WBL0AVpwrg 3:24; NeedItMakeIt zI8OgRRF5d8 |
| Dovetails on a panel | Two per edge, one near each end, and the next edge crosswise | One pair stops outward movement, the crossed pair stops lifting | The panel hinges round a single joint or slides out | Crossed pairs: maker. Near the ends: reading. Print N Repeat fOFZ8MdYnHU 5:23, 6:03 |
| Rib between two walls | Diagonal, from wall to wall, or fill the area instead | A level rib is a bridge and sags in print | The rib droops and carries nothing | Maker. Slant 3D 8vz9b0zNMVg 1:01, 5:59 |
| Flexure beams | At the two outer edges of the moving block, as long as the side allows, the same on both sides of the centre | A longer beam has less stress, and a matching pair moves the block straight | Short beams crack at their ends, a single side tilts the block | Length: maker. Layout: reading. Stephen Duke xbGP8WI_rxI 0:31, h3YcNqUmC-0 1:06 |
| Hook and slot in a thin case wall | In the middle of the short ends. First thicken the wall there, then cut the slot behind the hook, all slopes at 45 degrees | The slot takes material away just where the wall has to bend and hold | The tongue breaks at its root, or the slot cuts through the outside | Material and slopes: maker. Middle of the ends: reading. Protolabs dahn-9FePeM 1:20, 3:56, 4:40 |
| Seam between box and lid | Near an edge or running at a slant down a side wall, not across the middle of the visible face | The outer lines run all round and the eye follows the edge | A step or colour line stands out on the front | Maker. Slant 3D W5WdUF4Y_FI 2:53, 3:47 |

### Moving parts
| What | Put it | Because | Otherwise | Whose reason, and where to see it |
|---|---|---|---|---|
| Pivot of a linkage | A full eye wider than the bar, held by a plate on both sides | With both ends held the pin is cut in two places instead of being bent | The pin leans and the hole wears oval | Held on both sides: maker. Wide eye: reading. Macshay Creations oGIzqg5BPuQ 5:21, 7:00; Garage Engineering LEkQY2H6_vs 10:41 |
| Rack that drives two jaws | On the centre line, between two mirrored gears | Both jaws get the same push at the same time | The rack is pushed aside and one jaw leads | Both in step: maker. Centre line: reading. Macshay Creations oGIzqg5BPuQ 1:25, 4:08 |
| Joint of an arm | Held above and below, the two holds as far apart as the hub is tall, with two arm tubes one above the other | Height turns play into a small angle, and two tubes stop the arm from twisting | The arm tip droops and wobbles | Reading. James Bruton 1oVEH2k6rjY 2:10, 6:57 |
| Pulley at the end of a tube | Half inside a fork, one bolt through both cheeks, with the tube widening before the fork | The cable pulls the pulley to one side; two cheeks hold it straight | The bolt bends and the cable jumps off | Reading. Androofroo uJiauHFUbn8 3:30, 10:07 |
| Legs of a parallel joint | Pivots evenly spaced near the rim of the plate, legs bent outward | A wide circle is stiffer, and the centre stays free for cables | The legs hit each other or trap the cable | Reading. Skyentific tcDDDaSMW0I 2:03, 4:21 |
| Foot of a tall arm | Spread well beyond the first joint | The weight of a stretched arm must stay inside the foot | It tips over when it reaches out | Reading. Skyentific tcDDDaSMW0I 16:12; James Bruton 1oVEH2k6rjY 8:11 |
| Gears beside each other or beside a wall | A small raised ring close to each shaft, so only the ring touches | A small ring close to the axis has little drag | The whole side faces rub and jam | Reading. Christopher's Factory Tn0N-na8lUc |
| Test or drive arm on an output | Wide round hub with a circle of screws, solid there, then narrowing to the tip | The turning force is highest at the hub | The arm breaks before the gearbox does, which happened in the maker's first test | More walls: maker. Shape: reading. Michael Rechtin G0DcM60lWSw 6:40 |
| Bearing seat in a hollow arm or base | Join the seat to the outer wall with thin ribs all round, and put the lid screw posts in the rim | A bearing seat standing alone on a thin floor tilts under load | The joint leans although the bearing is good. The maker saw the base joint flex in plastic | Flex in the base: maker. Ribs: reading. How To Mechatronics 1QHJksTrk8s 4:35, 7:08 |
| Printed shaft | Lay it flat on the bed, so the layers run along its length | The side force then crosses the lines instead of pulling layers apart | The shaft snaps between two layers | Maker. Model FACTORY Builds gocSfy8zPko 6:13 |
| Pins and output bolts of a reducer | Hold every pin at both ends, between two plates | The gear pushes sideways on the pin | A pin held at one end leans, and the load goes to a few pins only. The maker's first version broke at the cam | Cam held at both ends: maker. Pins: reading. James Bruton tgEOpl880KM 3:06, 5:41 |
| Large output bearing of a joint | Between the two screw circles: closing screws outside it, output screws inside it | The next link then hangs on the wide bearing and not on the motor shaft | The shaft bends, or the screws are blocked by the bearing | Reading. Koshiro Robot Creator Y_6SMIFWOcY 7:48, 8:25; James Bruton tgEOpl880KM 7:24 |
| Servo joint | As a fork: servo fixed in one cheek, bearing in the other, with the far side free to slide a little. Metal horn for the shoulder | The servo only turns, the fork carries the weight | The servo gears carry the arm, and a plastic horn loses its teeth, which happened here | Maker. OmArTronics kEEwkNeE9UQ 8:23, 33:53 |
| Two plates of an open gearbox | Spacers at the corners just outside the big gear (at least 2.5 mm from the teeth), a bearing for the output shaft in both plates, plate edge drawn tightly round these circles | Two plates on wide spacers hold the shafts parallel, and only needed material stays | The plates lean and the teeth meet at an angle, or a spacer touches the gear | Gap and tight outline: maker. Wide spacers: reading. The Skyline Spartabots t3fg5e-PKNc 7:40, 11:46, 15:52 |

### Layout of parts
| What | Put it | Because | Otherwise | Whose reason, and where to see it |
|---|---|---|---|---|
| Arm that carries weight | Deepest at the support, thinner toward the tip, heaviest item nearest to the support | The bending grows toward the support | It bends or cracks at the support while the tip is heavier than needed | Reading. Teaching Tech yP7_qZ_Mi78 2:32, 9:56 |
| Cable of an actuator | Leaves on the side away from the output | Nothing turns there | The next link hits or winds up the cable | Reading. R.Botic v3g2VdduawI 0:22 |
| Housing outline | Follow the parts with an even wall, with ears only where screws are | Less weight and size, and every wall supports something inside | A plain box is bigger, and its flat walls bend | Reading. Mishin Machine WMgny-yDjvs 3:55; R.Botic v3g2VdduawI 2:42 |
| Soft ribbed gripper finger | Hold only its wide base, keep the long contact face free | The finger wraps round the object only if it can bend | Held higher up it works as a stiff bar | Reading. Tazer rel5jg5wjvk 0:34, 5:51 |
| Slots in a ring that holds blades | Start at the outer edge and stop well before the inner hole; use two rings at different heights | The ring stays closed, and two heights stop the blade from tilting | The ring falls into pieces, or the blades lean | Reading. MangoJelly Solutions 9WTvdZIBp9U 16:05, 21:41 |
| Motor of an arm joint | Back toward the previous joint, with a belt to the axis, and vent holes in the wall round it | Weight near the previous joint is easier to lift, and an enclosed motor needs air | The arm lifts its own motors, and they get hot | Air: maker. Place: reading. Skyentific oFCUw1pXlnA 3:53, 4:44 |
| Motor and steering servo of a small car | On a narrow spine along the middle, between the axles | Left and right weigh the same, and the wheels keep free room to turn | The car pulls to one side, or a wheel hits a part | Reading. Model FACTORY Builds gocSfy8zPko 8:36, 20:33 |
| Cable at an arm joint | Through the hollow centre of the joint, or as a small spare loop beside it. Plug at the foot of the arm | The length changes little near the axis, and the arm comes off in one go | The cable pulls tight at one end of the movement | Maker. FRC 971 EHXUFjTa-A4 31:06; OmArTronics kEEwkNeE9UQ 24:46 |
| Shell of an arm link | One stiff half carries motor, reducer and bearings, the other half is only a cover, with small screws right along the edge | All axes sit in one part, so they stay in line, and the cover can come off | With the bearings shared by two halves every opening moves the axes | Two halves: maker. Alignment: reading. Mishin Machine qJvvW9VOMgw 11:30, 14:27 |
| Wheels on a round robot | On the middle line of the plate and inside its edge, electronics between them | It turns on the spot and nothing sticks out to catch | A wheel or corner hooks on a wall while turning | Reading. Nikodem Bartnik DrWF_xTzURI 7:01, 7:28 |
| Motor of the turning base, drivers and power supply | Beside the arm on the ground plate, in a vented box, not on the arm | Nothing that stands still has to be lifted or turned | The arm is heavier and the cables twist | Reading. DIY Engineers nWLDvBrn2no 0:38, 3:48 |
| Tie beam between two ends of a flat chassis | On top, from the front housing to the rear housing | Plate and beam form a frame, which bends far less than a plate | The plate bends and the shaft comes out of its place, which happened here | Maker. curv lab SWU7tfwpoAk 9:39, 12:42 |
| Openings in a chassis plate | Mark the hole pattern of every part first, then cut openings only between them, leaving diagonal strips | The plate also stiffens the frame | A part loses its fixing, or the frame goes out of square | Diagonal strips: maker. Order: reading. Ozone Robotics 0RI9MWFob0A 9:37, 12:05 |
| Motor clamps of a small fighting robot | In the base and not on the lid, in the corners, holding on both sides of the wheel | With the lid off everything still stays in place | Taking off the lid pulls the motors out | Maker. RockoRobotics 7JmhKSYnfbo 4:45, 5:28 |


## Where the makers disagree
- **Ribs:** good in moulded parts (Rapid Direct), usually wrong in printed ones (Slant 3D, Alexandre Chappel). Ask how the part is made first.
- **Infill or walls:** nearly all say walls. Some used 85% infill on crash parts (curv lab, Michael Rechtin), after a break.
- **Screws or inserts:** inserts for joints opened often. For joints opened rarely the test results for a direct screw came close to the good inserts.
- **Planetary or cycloidal:** one test favours planetary for simple builds (Naz Louis), another favours cycloidal for strength (How To Mechatronics). Design and quality of the build decide.

## Checklist for modeling through an agent and an MCP
My reading: this turns the lessons above into steps that an agent can run.

1. Write the envelope, bought parts, loads and motion as numbers before any geometry.
2. Create the layout: axes, centre distances, outer limits, no-go volumes. Name everything.
3. Put all sizes in one table, with one clearance value per kind of fit.
4. State the print direction and the bed face of each part.
5. Build solids, then cuts, then holes. Fillets last, each in a separate try.
6. Take mating shapes from one shared sketch and apply the gap once.
7. After each step check: one connected solid, valid shape, expected size and volume.
8. Change every main size by 20% both ways, and every count by one. Rebuild.
9. Look at the part from several sides and in a section. Do not trust a text-only check.
10. Sweep each joint through its full range with every neighbour, cable and tool present.
11. Go through the assembly order, including screwdriver access.
12. Export a small fit sample first, and the full part after it fits.

## Limits, so nobody overstates this
- "Studied" means the full spoken text was read from start to end (191 videos). For 70 of them 20 still frames were looked at as well. The other 121 were judged clear from their text, and the picture was **not** looked at, so details shown only on screen are missing.
- The CADelics series has no speech. For each of its videos 20 still frames were looked at.
- Nobody watched whole videos. Steps between two frames can be missed, and sizes are quoted only where they could be read.
- "Reading" in the placement tables means that the reason is mine, from the picture or from basic mechanics. The maker did not say it.
- Transcripts are automatic for many videos and contain hearing errors. Unclear numbers were left out.
- Some channels weigh more: Slant 3D (18 of 200) and James Bruton (13 of 200). Slant 3D sells printing, so its advice favours print farms.
- Some rows are strength tests, teardowns, talks or explainers rather than modeling sessions. They are counted because they explain why a joint or wall is shaped that way.
- All numbers are the makers' own claims from their printer and plastic. Nothing was printed, built or tested by us.
- Titles, channels and lengths were compared with YouTube for 199 of the 200. One video has been set to private since its transcript was read. The program is "not stated" where the video did not say.
- The videos belong to their makers. This file holds short summaries in own words, no transcripts.

## Files
- `youtube.csv`: one row per video with link, method, techniques, reasons, the rule taken from it, the times of the frames and what the picture added
- `youtube-placement.txt`: the placement tables as plain lines for other tools
- `youtube-rejected.csv`: videos looked at and not counted, with the reason
- `youtube-scripts/`: small helper scripts
