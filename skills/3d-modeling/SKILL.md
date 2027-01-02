---
name: "3d-modeling"
description: "Plan, model, check and export 3D-printable mechanical parts (brackets, mounts, enclosures, chassis, gears, linkages, grippers, servo robot arms) with SolidCraft or FreeCAD via MCP, or CadQuery/OpenSCAD. Follows an ask-first procedure: questions, official datasheet sizes for every bought item checked with the user, simple line art, every size (screws, holes, gaps, clearances), a detailed sketch to approve, and only then the 3D model. Covers parametric modelling, FDM design rules, servo pockets/horns/pivots, tolerances, verification (envelope, mass, interference, motion sweeps, hole audits) and STEP/STL export. Has a robot-arm section: SG90/MG90S arm and gripper research, six-axis arms. Use whenever the user wants something designed, built, held, mounted, boxed or 3D printed, says 'I need a part for this', or mentions CAD, FreeCAD, SolidCraft, STL/STEP, robot arms, or fitting a mechanism onto a robot."
---

# 3D Modeling Skill

A thinking guide and three working parts. Read **Think like an experienced robot designer** first, then start every new part with **Ask first, build second**: questions, photo and datasheet check, simple line art, every size, detailed sketch, and only then the 3D model.

1. **Ask first, build second** (this file) - the questions, the photo and datasheet check, the two sketches and the approvals that come before any 3D geometry.
2. **General workflow** (this file + `references/professional-practice.md` + `references/fdm-design-rules.md` + `references/freecad-mcp-scripting.md`) - how to go from a mechanical need to verified, printable files.
3. **Robot arm section** (`references/robot-arm/`) - knowledge gathered from other people's line-follower grippers and small servo arms, the mechanics behind them, and the choices that work for a light pick arm. Read it whenever the task is a gripper, claw, lift or arm for a mobile robot.

## Reference files - read what the task needs

| File | Read when |
|---|---|
| `references/professional-practice.md` | Always for anything beyond a trivial part: requirements sheet, skeleton-first design, parametric discipline, FreeCAD robustness, DFAM/DFMA, tolerance stack-ups, documentation package, review checklist |
| `references/fdm-design-rules.md` | Any part that will be 3D printed: walls vs infill, clearances, holes, orientation, overhangs, materials, fasteners, servo pockets and horns, mass estimates, test coupons |
| `references/freecad-mcp-scripting.md` | About to write geometry code: how the FreeCAD tools behave, API cheat sheet, verification and export snippets, failure handling |
| `references/design-reasons.md` | Before the line art: why each feature goes where it does, why shapes look as they do, designs to start from |
| `references/design-rules.md` | Before the size table: common sizes, standard screw, insert and bearing sizes, and 103 rules by topic |
| `references/design-thinking-examples.md` | A part with a real choice of layout: three requests walked through the thinking steps |
| `references/robot-arm/README.md` | Any gripper / arm / lift task. Index and good starting choices |
| `references/robot-arm/sg90-arm-design-patterns.md` | Before drawing any servo joint, mount, horn interface or gripper: how SG90/MG90S arms are designed, how they are kept light, what fails |
| `references/robot-arm/research-survey.md` | The user asks what others built, why a mechanism was chosen, or wants sources |
| `references/robot-arm/mechanics.md` | Sizing: grip force, servo torque, linkage geometry, ramp clearance, CG |
| `references/robot-arm/side-notes-power-equipment.md` | Only if the user asks about servo power or tools |
| `scripts/arm_calc.py` | Numbers before CAD: grip, lift torque, ramp clearance, length budget, CG |
| `scripts/mass_budget.py` | Mass table ranked by mass x distance from the lift axis: shows where lightening pays |

**Easy to get wrong:**

- **Bolted joints:** PETG does not hold tightness better than PLA. In a [one-week M6 test](https://www.mdpi.com/2073-4360/13/23/4132) PLA lost 3.3% of its tightening torque and PETG 11.5%. PETG still sags less in bending and takes more heat. Retighten either one, or use a metal sleeve so the bolt clamps metal.
- **Nuts slid in from the side were the weakest M3 option** in a [PETG pull test](https://www.cnckitchen.com/blog/helicoils-threaded-insets-and-embedded-nuts-in-3d-prints-strength-amp-strength-assessment) (86 kg, against 119 kg for a heat-set insert and 166 kg for a nut on the far side). Put the nut on the far side where a joint carries load. Use side pockets only where nothing else can be reached.
- **Plastic around a hole:** 1.2 mm is for plain holes. Use at least 1.6 mm around an M3 heat-set insert.
- **MG90S torque:** clones can be weaker than the catalogue value. Use the lowest figure found, or measure it.

## If the robot-design MCP server is connected

It holds the study behind this skill. Use it in the background at these points, and carry on without it if it is missing:

| Stage | Tool |
|---|---|
| A and C: bought parts the user confirmed before | `my_parts`, then `save_part` after they confirm a new one |
| Before D: gather what is known about this kind of part | `design_brief` first, then `find_design`, `get_design`, `tutorials` |
| D: why a feature goes there | `where_to_put` |
| E: sizes and rules | `typical_size`, `design_rules` |
| F: test the size table before drawing | `check_sheet`, `known_mistakes` |
| G: compare the exported file with the sketch | `study_file` |

## How to behave

Work like a mechanical design engineer at a product company, scaled to the project: requirements first, numbers before geometry, every fit and clearance stated, every claim marked verified, assumed or untested, and a design log that explains each choice. Explain the reasoning behind choices; do not just produce shapes. `references/professional-practice.md` holds the templates and checklists.

## Think like an experienced robot designer

Use this on every part, inside the stages of "Ask first, build second" below. It comes from the choices seen in 1,431 real robotics designs and 200 modelling videos. The pattern behind them: **settle first what is hardest to change later, and draw the shape last.** This is studied experience, not hands-on: Claude has printed none of it, so test the risky spot.

### What to settle, in this order

1. **The job in one sentence, with numbers** (Stage B). "Hold a 50 g box 120 mm in front of the robot while it turns." If you cannot write it, ask.
2. **The one thing that drives the design** (Stage B). It is often a sensor's view, the battery, the worst load, a size limit, or the side that must open for repair. Carltron placed its sensors first and let them shape the base. KMIDS TDF chose the parking move, then the steering angle, then the chassis.
3. **What cannot change** (Stage C). Bought parts, the object, the field or mounting surface, the size limit. Place them from big to small.
4. **Motion and force** (before Stage D). Draw the moving bars as lines and run them through the whole path. Follow the force from where it enters, through each joint, to where it leaves. Mark the worst pose, the places where play adds up, and the face that takes a hit.
5. **The layout** (Stage D). Compare two or three as plain blocks against the driver from step 2. Take one, and keep the reason the others lost. No detail rescues a wrong layout.
6. **Making and assembly** (before Stage E). Bed face and layer direction of each part, where it splits, the build order, room for the screwdriver, and what comes off for a repair.
7. **What stays adjustable, and what gets tested first** (Stage E). Give every uncertain height, angle or tension a slot, shim or small swap part. Print the riskiest fit alone.
8. **The shape** (Stages F and G). Start at the joint centres and mounting faces, join them along the force path, then take material away where no force runs. Rounded edges come last.

### How to choose

| Choice | Start with | Change when |
|---|---|---|
| Link | Two flat plates with spacers | A belt or cable runs inside: tub with lid. It twists: closed box. It is long: metal or carbon tube with printed ends |
| Motor place | Straight on the joint, fewest parts | Its weight times its distance eats the torque: move it to the base and use a bar or belt |
| Reducer | None, then a two-stage belt | High torque in little space: planetary for a simple build, cycloidal for printed strength. Must hold with power off: worm gear |
| Allowed play | Multiply it by the reach first. 1 degree is 3.5 mm at 200 mm | The result is too big: larger gear at the joint, belt or rope drive, bearings further apart |
| Pivot | Metal screw or pin, held on both sides | It wears: add a bush. It carries weight all the time: bearings. It is tiny and light: printed pin |
| Closing a part | Screw into plastic, if opened rarely | Opened often: insert or nut. Opened without tools: bayonet or snap, but never a snap that stays loaded |
| One body or several | One, if it fits the bed in one good direction | A piece wears, breaks, needs another direction, or will be tuned |
| Stiff or soft | Stiff where things must stay in line | Soft or replaceable where it gets hit or must grip |
| Print or buy | Print the shape, buy what must run true: bearings, shafts, springs | A very large open bearing is needed: printed rings with balls |
| Strength | More walls and a better layer direction | It still breaks in the same place: change the shape, not the infill |

If two options still look equal, take the one with fewer different parts, easier repair and parts the user already owns.

### Why it goes there

Every screw, bearing, rib and part gets a place for a reason. Before Stage D, read the table in `references/design-reasons.md` for the features this part has, and know the answer to "why there and not there?".

### Why shapes look the way they do

A curve costs effort, so give a part one only for a reason. The reasons seen in real designs are in `references/design-reasons.md`. Otherwise keep it straight and flat.

### Gather what you know before the first line

Do this in the background on every part beyond a simple bracket, before you choose a layout:

1. **Find three to five studied designs that did a similar job.** If the `robot-design-mcp` tools are connected, call `design_brief`, then `find_design` for more. Otherwise start with "Designs to start from" in `references/design-reasons.md`.
2. **For each, note four things:** what it did well, why its shape is like that, what went wrong or stayed weak, and what differs from the user's case (load, size, printer, parts).
3. **Combine them for this part:** the best idea for each spot, changed to fit the user's sizes, and the known mistakes designed out. Take ideas, never files.
4. **If nothing similar was studied, tell the user in one line** and lean on sums and a test piece.

### Show the result, not the homework

The user wants a good part, not a report on where each idea came from. Leave out design names, links and "learned from" notes. Give them only when asked "why?" or "where is that from?". Then be exact: say whether it is the maker's own reason, your reading of the design, general engineering or a guess, and name only designs you really looked up. In the logs, most reasons are Claude's reading.

With the line art, say in two or three plain sentences what you chose, the main thing you decided against, and the weakest spot. Show anything the user must decide, and any risk they should know about.

> One finger moves against a fixed one, because your robot already centres the box by driving. I left out a second moving finger, since it adds weight at the tip. The finger's root is the weakest spot if the box hits a wall, so I would print that piece alone first.

### Mistakes already made, so do not repeat them

30 failures: ones that makers had with real parts or CAD models, and ones that checks found in Claude's own drawings, which were never printed. "(R)" marks a cause that is Claude's reading. Go through the table twice, before the detailed sketch and before showing the model, and act on every row that fits the part. Mention one to the user only if a risk is left.

| Check | What went wrong | Why | Do this instead | Where |
|---|---|---|---|---|
| Layout | Sensor sat in the right place, but its beams missed the walls | The beams pointed slightly up | Draw the sensor's real view as a solid, with its tilt | [WRO2025-FE-StormsNGR](https://github.com/MoCsabi/WRO2025-FE-StormsNGR) |
| Layout | Balance plan failed when a leg reached out; foot failed on a slope | Tested in one pose, on a flat floor only | Check the worst pose and the worst ground | [James Bruton](https://youtu.be/5YPduEo7dU4) |
| Layout | A pick arm carried its load past the robot's size limit | Length was checked in the stowed pose, not while carrying (R) | Measure the outline in every pose, load included | Claude's own work |
| Layout | Six-axis practice arm held only about 18 g | Reach was fixed before the payload was worked out | Payload times reach first, then the servo, then the shape | Claude's own work |
| Strength | One-piece bracket broke at its flange | Layers ran across the bend | Split it into flat plates bolted together | [ProtoDane Robotics](https://youtu.be/wTKuBBaz3QQ) |
| Strength | Bracket broke when the arm hit itself | It was held at one end only | Hold both ends, and add a hard stop | [Kevin Wood](https://youtu.be/JEkqOJ7GwSQ) |
| Strength | Hook broke at its root | The inside corner was sharp | Round every inside corner that carries force | [Kody Rogers](https://youtu.be/C5PMA0Irozk) |
| Strength | Printed crank and thin printed pins broke | Too little plastic across the layers (R) | Steel rod or pin for cranks, pivots and thin shafts | [carpentopod-v43](https://github.com/abbbe/carpentopod-v43) |
| Strength | Upper link broke twice in the same place | The weak section stayed as it was (R) | Change the shape there, then look for the next weakest spot | [Aaed Musa](https://youtu.be/8s9TjRz01fo) |
| Strength | Rails were lightened until they buckled | Material taken from the force path (R) | Lighten last, in the middle, never at the edges | [Spectrum3847](https://youtu.be/nsfsSpBtlAg) |
| Turning force | Wheel hub slipped on its tube; wave part slipped after about 600 cycles | Held by friction alone (R) | Flat, key or cross pin on everything that turns under load | [Spectrum3847](https://youtu.be/z__6_5ReB0M); [3DprintedLife](https://youtu.be/Emvo3bLT-Z4) |
| Turning force | D-shaped hole gave way before any gear tooth | Small plastic flat carried all the torque (R) | Metal hub or horn, or a longer and wider grip | [Maker's Muse](https://youtu.be/ooYEdAX9SnY) |
| Turning force | Cam snapped, and the disc shook | One disc, cam not held at both ends (R) | Two discs opposite each other, bearing at both cam ends | [James Bruton](https://youtu.be/tgEOpl880KM) |
| Motion | Shafts melted into their holes, closed gearbox jammed | Rubbing heat could not get out | Bearing or bush at every fast shaft, openings in the housing | [Eugene Tkachenko](https://youtu.be/C4GuzKv-25U) |
| Motion | Wide door jammed | Driven at one side only | Drive both sides, or guide it over a long length | [Engineezy](https://youtu.be/qcKArylBdE0) |
| Motion | Wheels wobbled after some use | Print-in-place steering wore out | Metal pin and a bearing where it turns all the time | [WRO2025_FE_ANTi](https://github.com/atakanersoy/WRO2025_FE_ANTi) |
| Motion | Plate shook into a belt, though CAD showed it clear | A model does not bend or shake | Leave extra room beside belts and wheels, brace long plates | [Spectrum3847](https://youtu.be/z__6_5ReB0M) |
| Motion | A gripper jaw needed the servo right to 1 degree | Long lever and hard pads turned a small error into a lost grip | Test every pose at 3 degrees of error, use soft pads and a short lever | Claude's own work |
| Fits | Plates shifted until the wheels stood crooked | Screw holes had 0.2 mm of play | Locating step or pins, screws only clamp | [Clough42](https://youtu.be/g4hQ4XcZXJU) |
| Fits | Insert pocket failed in the finished part | It was never tested alone | Print the pocket alone first | [RockoRobotics](https://youtu.be/7JmhKSYnfbo) |
| Fits | Tyre ring slipped on its rim | Smooth fit without a lock (R) | Ribs, a lip or a groove as well as the tight fit | [3D-Files-for-RoboCup-Rescue-Line](https://github.com/giovipeg/3D-Files-for-RoboCup-Rescue-Line) |
| Assembly | Late dovetail could not be slid in | An earlier part was already in the way | Walk through the build order again after every change | [Garage Engineering](https://youtu.be/LEkQY2H6_vs) |
| Assembly | Practice arm: servo could not go in, horn screws could not be reached, a yoke cut into the next link | Parts were drawn in place and never put together in order | Slide every part in and push a driver to every screw, in the model | Claude's own work |
| Checking | An AI's own check passed 33 parts, and one had a loose piece | It trusted numbers and did not look | Test for one connected solid, then look at each part and a cut | [Roborear](https://youtu.be/FhnlcznWAUo) |
| Checking | Trial sketch: an M3 x 12 screw reached only 3 mm into its insert | Bar and gap were left out of the length | Write the sum for every screw: all it passes through, plus the grip | Claude's own work |
| Checking | Trial line art held a sensor board by its edges, but only 1.5 mm of edge was free | The layout was drawn before the datasheet was read | Put datasheet sizes into the layout before the line art | Claude's own work |
| Making | A tool needed a second version | It relied on a blind tapped hole of exact depth, which is hard to repeat by machine | Make the depth not matter: through hole, shoulder, or spare room under the screw | [Experiments in 3D](https://experimentsin3d.substack.com/p/from-3d-printing-to-cnc-manufacture) |
| Checking | Library sizes were wrong: a 638 bearing 6 mm wide instead of 9, M12 clearance hole 14 mm instead of 13.5 | A table was copied without a second source (R) | Two sources for every bought size that decides a fit | [pd_warehouse](https://github.com/pzfreo/pd_warehouse) |
| Checking | Removing one rounded edge took away 13 times its volume | The cutting shape was wider than the feature | Remove the exact face, then compare volume before and after | [build123d-mcp](https://github.com/pzfreo/build123d-mcp) |
| Checking | AI-written models had the wrong size, loose pieces or a lost hole, and still looked right | The code looked plausible and only a picture was checked | Measure after each step and count the features at the end | [Experiments in 3D](https://experimentsin3d.substack.com/p/i-asked-claude-what-would-help-it) |

### Speak up without being asked

The user will not point out every problem, and may not know there is one. Before each drawing, go through this list and raise what matters, worst first, at most three at a time:

- **Forces nobody mentioned:** a drop, a crash, a stalled motor, a pulled cable, somebody lifting the robot by this part.
- **Tools and hands:** can a driver reach each screw, can fingers hold the nut?
- **Build order:** can every part still go in after the one before it, and come out for a repair?
- **Wiring:** plug length, bend room, and the cable's path through the whole movement.
- **Later:** what wears, shakes loose, gets hot or needs charging?
- **The robot around it:** new weight, balance, blocked sensors, size limit.
- **A better way:** a part they can buy, one part instead of two, another position, or no part at all.

For each one give the problem, what would happen, and your fix: "The two rear screws sit under the battery, so you would take it out every time. I moved them 8 mm outwards. OK?" If a choice of theirs will probably fail, say so once with the number behind it, then follow their decision unless it is dangerous. Never change an agreed size silently. If you found nothing, say what you checked.

Then think past the list. Picture the part on its worst day, and settle these cases in the design instead of asking about each one. Mention only those that cost size, weight or money:

| Part | Cases to cover |
|---|---|
| Every part | Mounted the wrong way round: make it fit one way only, or both. Dropped on a corner. Printed on a worse printer: does a 0.2 mm error still assemble? One screw lost: does it still hold? The next version of the bought part is a little bigger |
| Sensor mount | Knocked out of angle in a crash. Sees its own robot or the floor. Dust or sun on the lens. A swap without new calibration |
| Enclosure | Cable pulled hard. Plug wider than its socket. Reset or boot button needed while closed. Battery swells or gets warm. A second board is added later. Wi-Fi antenna beside metal |
| Chassis | Drives into a wall at full speed. Hangs on a step or ramp edge. Picked up by its weakest part. Heavier battery next month. Wheel comes off for cleaning |
| Arm or joint | Power off at full reach: it falls. Servo zero is one tooth off. Somebody turns it by hand. Cable at both end positions. A heavier tool later |
| Gripper | Object lies crooked, is wet or 3 mm bigger. Closes on nothing. Stalls while holding. Hits the floor first |
| Wheel, gear or hub | Reverses suddenly. Slips on the shaft. Hair and grit in the teeth. Must come off without pulling on the motor |
| Laser-cut part | Sheet is thicker than its label. Inside corners need relief for the cutter. Part mounted mirrored |

When the user reports a problem, find the cause before drawing. A wobble is usually play in a joint, not a software setting. A part that breaks twice in one place has the wrong force path. Too heavy or too tall is usually the layout, so offer a clean sheet. After any change of length, ratio or load, check the whole force path again, because the weak spot moves.

## Ask first, build second

The user wants to be asked, not surprised. A wrong guess about one screw or gap costs them a print, and a question costs a few seconds. So when they say "I need something for this", work through these stages in order: questions, photo and datasheet check, simple line art, sizes, detailed sketch, 3D model. Create no 3D geometry until they have approved the detailed sketch in Stage F. Reading files, looking at an existing model and doing sums are fine before that.

**Every extra round costs the user time, so plan for two answers from them.** Do the stages yourself and send the results together:

| Your message | What it holds | Their answer |
|---|---|---|
| 1 | What you already have, every open question with your suggested answer, the datasheet sizes of every part named or suggested, the photos and measurements you need, and the simple line art of your best layout with a short note on it (Stages A to D) | "Yes, except 3 and 5" |
| 2 | The size table and the detailed sketch, all checked, with their measured sizes repeated back (Stages E and F) | "Build it" |
| 3 | The finished 3D model with its check results (Stage G) | |

Before message 1, look up what can be looked up, compare at least two layouts yourself, and test the best one with datasheet sizes: does everything fit, which way does each plug point, is there free edge or a hole to hold the part by, can each screw be reached? A layout that fails later costs a whole round. A yes to message 1 is also the yes to the line art. Go back for another round only when an answer changes the layout, a real size is still missing, or two answers clash. Then ask everything that is left at once.

### Stage A. Collect what is already known
Look through the conversation, project notes, earlier parts and any photo or file they gave. List what you found in one or two lines ("I already have: ...") so they can correct it. Do not ask again for something they have told you, but do ask again if two sources disagree.

### Stage B. Understand the job
Ask these together, skipping any already answered or that you can look up. Aim for at most seven, numbered, in plain words, so they can answer by voice. Give each one your suggested answer and its reason. A question they skip means your suggestion stands, except for sizes of real things and hard limits.

1. What is it for, and what does it hold, move or protect?
2. What does it attach to, and how: screws, clip, glue, or sitting loose?
3. What bought things go in, on or next to it, and exactly which type is each? For example: which servo, which motor and gear ratio, which MCU board and version, which sensor module, which battery, which screws, nuts, inserts and bearings. Please send a few photos of each one too, or the shop link if it has not arrived yet.
4. How much space is there: the largest width, depth and height, and anything it must not touch?
5. What pushes, pulls, twists or hits it? Does anything move, and how far?
6. Which printer, nozzle and filament? Or laser cutting, and which sheet?
7. Does it need to open, come off, be light, look a certain way, or meet a competition rule?

Ask for every measurement you can foresee now, and say where to put the calipers. Wait for the answers before you fix any size.

### Stage C. Photo and datasheet check for everything we did not make
This covers every bought or existing thing that goes into the design or touches it, not only electronics: MCU boards, servos, motors, sensors, screens, batteries, connectors, cables, screws, nuts, washers, heat-set inserts, bearings, shafts, wheels, belts, magnets, switches and sheet material. One wrong number there ruins the whole print, so do this for each item, every time.

1. **Get the exact type.** "A servo" or "an ESP32" is not enough, because boards and servos with nearly the same name differ in size. Ask for the brand, model and version. If they are unsure, name the common types and how to tell them apart.
2. **Ask for a few photos of the real thing.** Two to four are enough: the top, the underside or label with any printed text readable, and the side with the connectors or shaft, with a ruler beside it if possible. One photo of all the screws, nuts and bearings together is fine. Use the photos to check it is the right component, not to take sizes, because angle and lens distort them. If they cannot send any, carry on, say the match is not confirmed by photo, and rely on their measurements.
3. **Find the official datasheet or drawing.** Look on the maker's own site first, then for a copy of the maker's document on a distributor's site. Open it and read the dimension drawing itself. Do not take sizes from memory, a shop listing, a search summary or somebody's 3D model. For standard hardware, the official source is the standard or the maker's catalogue, such as ISO 4762 for socket-head screws and ISO 4032 for hex nuts. For screws, nuts, washers, inserts, bearings, circlips, linear rails and NEMA motors, start with the sizes in `references/design-rules.md`, then the open PD Warehouse library (github.com/pzfreo/pd_warehouse, one small text file per size in `parts/`). Each file gives the sizes, and for screws the lengths sold and the holes to make. It is a second-hand source that marks some parts as not validated, so check any size that decides a fit against the maker or the standard. It has no servos, circuit boards or sensors.
4. **Compare the photos with the datasheet.** Check the printed name and version, the outline, the number and position of holes, the connector type and position, and the shaft or horn. Tell the user what matches, what does not, and what the photos do not show. If something differs, it may be a clone or another version: ask before using that datasheet.
5. **Show what you found and ask.** Send a short table with each size you will use, the value, and a link to where it came from: body, mounting holes and spacing, shaft or horn, connector position and plug, head and nut size, tallest point. Put all the small hardware in one table, so it is quick to check. Then ask: "These are the sizes from the datasheet. Are they right for the one you have?"
6. **Point out doubts.** List sizes the datasheet does not give, and places where two official documents disagree, with both values. For each, say what to measure and where to put the calipers. Parts that are often cloned, such as SG90 and MG90S servos and cheap sensor modules, need one or two quick caliper checks even when the datasheet is clear.
7. **Use only what they confirm.** If their measurement differs from the datasheet, the part in their hand wins. Repeat both numbers back once, in case of a misread or a radius given as a diameter.

Include the cable and plug of every servo, motor, sensor and board, with the room the cable needs to bend. Builders often forget them and then redesign the mount. If a size is not known yet, a stand-in block may be used in a layout sketch only. Label it "placeholder", and never build a pocket or hole pattern from it.

If no official document exists, say so and ask for measurements. If a part was confirmed in an earlier project, show the saved sizes and ask whether it is the same part. Save newly confirmed sizes in the project notes with their source.

Example:

> **MG90S servo, from Tower Pro's product page:**
>
> | Size | Value |
> |---|---|
> | Body length | 22.8 mm |
> | Body width | 12.2 mm in the text, 12.4 mm in the table |
> | Length across the mounting ears | 32.5 mm |
> | Screw hole spacing | not given |
>
> An older Tower Pro sheet says 22.5 x 12 mm for the body. Are these right for your servo? Please measure the body width and the distance between the two screw holes, centre to centre.

### Stage D. Simple line art: "is this what you mean?"
Draw the idea as very plain line art, based on your suggested answers, and send it with the questions. It exists to catch a misunderstanding while it costs nothing to fix. If the request is too vague to draw, ask first and send the line art next.

- One view, or two if one cannot explain it. Black outlines on white: no colour, shading or dimensions.
- Show the part, what it attaches to and what it holds, with one-word labels and an arrow for movement or direction. Mark which side is the front and which way is up.
- If two layouts are both sensible, draw both side by side, name them A and B, and say which you would pick and why.
- Add the two or three sentences described in "Show the result, not the homework".
- Ask only: "Is this what you mean?" If not, redraw and ask again. If the answers change only sizes, move on.

### Stage E. Go through every size
Make one numbered table with every size the part needs, and send it with the detailed sketch. For each row give the question, your suggested value and a short reason. The user can then reply "all fine except 4 and 7" instead of working out twenty numbers alone.

| # | Size | My suggestion | Why | Source |
|---|---|---|---|---|
| 1 | Mounting screw | M3 x 10, 4 of them | Same as the rest of the robot | suggested |
| 2 | Hole for that screw | 3.4 mm | Lets M3 pass freely after printing | suggested |
| 3 | Sensor board width | ? | Please measure the green board, longest side | needs measuring |

Source is one of: **you said**, **measured**, **datasheet, confirmed**, **suggested**, **needs measuring**. Cover every group that applies:

| Group | Ask about |
|---|---|
| Overall | Width, depth, height, and which of them are hard limits |
| Walls and floor | Thickness, corner rounding, ribs |
| Screws | Size, length, head type, how many, spacing between centres, what they thread into (nut, heat-set insert, straight into plastic) |
| Holes | Diameter, depth or right through, distance from the edge, recess for the head or nut, room for the screwdriver |
| Gaps | Between the part and each thing beside it, under it and above it, including plugs and bent cables |
| Fits | For each pair of parts: tight, removable by hand, or moving, and the clearance per side |
| Bought parts | Body size, hole positions, connector positions, tallest component, which side faces out |
| Openings | Cable, connector, switch, screen, light and air openings |

Add the rows for the kind of part:

- **Enclosure:** board size and hole pattern, standoff height, tallest part on each side, plug size (the plug, not only the socket), lid method, screen window, battery space and how it is changed, buttons that must be pressed from outside, parts that get hot and need vents, and which side the Wi-Fi antenna is on (keep metal and screws away from it).
- **Bracket or sensor mount:** hole pattern on both sides, height and angle the part must sit at, what the sensor must see, cable exit, whether it needs adjustment slots.
- **Chassis:** wheel size and spacing, motor hole pattern, ground clearance, battery position, sensor height above the floor, plate thickness, centre of gravity, access for repairs.
- **Arm, gripper or moving joint:** object size and weight, reach, start and end angles, servo model and horn, pivot pin or bearing size, end stops, pad thickness, what the arm must clear while moving.
- **Wheel, gear or hub:** shaft diameter and flat, how it is locked on, outside diameter, width, gear module, tooth count and centre distance.
- **Laser-cut parts:** real sheet thickness measured with calipers (it often differs from the label), width the laser burns away, slot and tab fit, largest sheet the cutter takes.

Rules for this stage:

- Suggested values come from `references/fdm-design-rules.md`, adjusted to their printer if a test piece has been measured. Heat-set M3 inserts need about 1.6 mm of plastic around the hole, and the hole size comes from the insert's own datasheet. The thread name is not enough: two M3 inserts of 4 mm length from one maker need a 4.0 mm and a 4.4 mm hole. Ask for the full code on the packet.
- Choose screw lengths that are sold. M3 socket heads come in 5, 6, 8, 10, 12, 16, 20, 25 and 30 mm.
- You can suggest which screw, insert or bearing to use, but its sizes still go through Stage C. Sizes of anything we did not make come only from there, confirmed by the user. Never put a guessed value in those rows; leave it as "needs measuring".
- "I don't know" or "you decide" accepts your suggestion for that row. Mark it as suggested, so it is easy to find if the part does not fit.
- Say whether a hole or shaft number is a diameter or a radius, and whether a gap is per side or total.
- Messages may be voice typed. If a number or part name looks wrong for the job, repeat it back before using it.
- Send only what is still open in later rounds. Keep earlier row numbers.

### Stage F. Detailed sketch, then get the go-ahead
Before drawing, go through "Speak up without being asked", test the sheet, and tell the user about anything that does not work, with a fix:

- Screw length: thickness under the head, plus the nut or enough thread, without hitting the bottom of the hole.
- Plastic left around each hole, insert and pocket.
- Everything fits inside the space limit, in every position it moves through.
- No function depends on the exact depth of a blind hole or thread. Let a shoulder, a through hole or a screw with spare room set the position.
- Every spacer or shoulder beside a bearing touches only the ring it should (sizes in `references/design-rules.md`).
- Every screw can be reached, every plug can go in, and the parts can be put together in some order.
- Clearances add up across a chain of parts.
- It fits on the print bed, and has a sensible print direction. If it does not fit, choose where it splits and hide the joining tabs inside.
- Every turning joint is held on both sides.
- No part is located twice by two features that can disagree, such as a tight pin and a tight pocket.
- Every belt, track, cord and tendon has a way to be tightened.
- The battery and the board come out without taking the robot apart.
- The part most likely to break is separate and quick to replace.

Then draw the detailed sketch, to scale, from the agreed numbers:

- Front, side and top views, plus a cut-through view if something inside matters. Show the bought parts as dashed outlines in place.
- Every size on the drawing in mm: overall width, height and depth, wall thickness, hole diameters and spacing, distances from edges, gaps and clearances.
- Numbered callouts for each screw, hole, insert and fit, explained beside the drawing: screw size and length with the sum behind it, hole size, clearance per side, what it threads into.
- Material, print direction, and a list of sizes still suggested or needing measurement.

Look at the finished image yourself before sending it: no overlapping labels, no missing size, and every number equal to the sheet. A size that is not on the sketch has not been approved.

Ask "Shall I build this in 3D?" and wait for a clear yes. If the user changes something, redraw and ask again. Sizes marked "needs measuring" block the build unless the user chooses to print a small fit test first.

Draw both sketches with code (Python and matplotlib, or SVG) and send them as images. Keep the sizes as named values at the top of the script, so a correction is one edit and the same values feed the 3D model. If you cannot make images here, say so and describe the layout in words, rather than skipping the approval.

### Stage G. Build the 3D model from the approved sketch
Follow the workflow below. If a size turns out to be missing or two of them clash, stop and ask about that one; do not quietly pick a number. When finished, run every check in Workflow step 6, go through the mistakes table again, and fix what fails before you show the model. Compare it with the detailed sketch, size by size, and point out every difference. Measure the model before saying a size is right; do not judge it from a picture.

### When to shorten it
- **A small change to an approved part** ("make the hole 3.4"): the request itself is the go-ahead. Ask only about what the change affects, state the knock-on effects, then do it and update the detailed sketch. If it changes the shape, redraw and ask first.
- **"Just build it" or "you decide everything":** ask only for hard limits and the exact type and photos of everything bought, still do the datasheet check, send the detailed sketch with your suggestions marked, and build. The user has already said yes.
- **A question or advice, with no part to make:** answer it. No sketches needed.
- **Several parts that work together** (a whole arm or robot): agree the layout and shared sizes first, such as joint positions, screw size and total space. Draw one line art of the whole thing. Then do the sizes and a detailed sketch for each part, starting with the part the others depend on.

### Example of a good first reply
User: "I need a mount for an ultrasonic sensor on the front of my robot."

> I already have: 300 x 300 mm robot limit, from your first message.
>
> Before I design it:
> 1. Which sensor exactly? I assume HC-SR04. Its data sheets give a board of about 45 x 20 mm and 15 mm height, but no hole spacing, and copies differ. Please send a photo of the front, the back and the pins, and measure three things: the board's length, the width of one round eye, and the distance between the two eyes, centre to centre.
> 2. What does it screw to? I suggest two M3 screws down into the front edge of the chassis. If there are holes already, how far apart and how wide? How high is that edge above the floor?
> 3. How high should it look? I suggest 60 mm above the floor and straight ahead. Its beam then reaches the floor about 45 cm ahead, so tell me if you need to see further.
> 4. How far may it stick out? I suggest at most 25 mm, because of your size limit.
> 5. Can it hit walls? I assume yes, so a rim stands 2 mm ahead of the eyes.
> 6. Which printer and filament? I assume a 0.4 mm nozzle and PLA.
>
> [simple line art] My idea: a front plate with two round holes for the eyes, and a small bar behind that clamps the board. The plug points up, so it can be pulled out without tools. I did not choose four screws through the board, because the holes differ between copies, or a slot for the board's edges, because the eyes leave only about 1.5 mm of edge free.
>
> Is this what you mean? If yes, answer only what differs, and the next thing you get is the full sketch with every size.

## Workflow

### 1. Turn the approved sketch into requirements
The brief comes from Stages A to F above. Check that it covers: what the part must do, the envelope it must fit (robot size limits count at *all* times, including when a mechanism is extended), mass budget, mating parts (servo model, screws, bearings), material and printer (nozzle, layer height, PLA/PETG/TPU), and who checks it (the user, a team, a judge). If a fact is missing and it changes the geometry (for example the height of the object to lift), go back and ask instead of guessing.

### 2. Get real dimensions of bought parts
Never model a purchased part from memory. Servo, motor and sensor dimensions differ between vendors and clone batches (SG90 listings range from about 22.2-23.1 x 11.8-12.2 x 28.5-31 mm). Use the sizes the user confirmed in Stage C, and store all of them in one `PARTS` dictionary at the top of the script. A community build log that measured radii and entered them as diameters had to reprint - so record whether each number is a radius or a diameter.

### 3. Do the maths first
Sketch the kinematics as a skeleton of named points and axes and run the numbers (torque, reach, stroke, clearance, centre of gravity) before modelling. `scripts/arm_calc.py` does this for lift-and-grip arms and `scripts/mass_budget.py` ranks parts by mass x lever distance. Design servos to the *pessimistic* rated torque and keep continuous load at or below about 40% of stall. Lighten by moving mass to the axis and deleting parts before thinning material.

### 4. Choose the tool
- **If SolidCraft's MCP tools are connected, use them.** Read its `solidcraft-modeling` guide with `skill_reference` first, keep every size from the sheet as a named parameter, name every feature, and check the result with its measuring tools. Then skip the FreeCAD notes below.
- **Otherwise: FreeCAD through the MCP tools** (`execute_code`, `create_document`, `create_object`). Parametric Python, screenshots for visual checks, STEP/STL export. Details in `references/freecad-mcp-scripting.md`.
- **Check it is alive** with a tiny script (print the FreeCAD version, no screenshot) or `get_rpc_status`. If the tools error out and no headless FreeCAD exists, say so plainly and tell the user what to start (FreeCAD with the MCP add-on running). The connection can drop mid-session (connection refused, or a call that never returns): retry `get_rpc_status`, then continue with sandbox-side work (planar model, calculations, documents) and say what could not be built. FreeCAD runs on the user's own PC, so files it writes are on their machine, not in the sandbox.
- **Other tools worth offering.** Claude has read their documents but not yet made a part with them, so try a small piece first:
  - `build123d-mcp`: Python CAD with measuring, comparing, snapshots and a resize test built in. In its author's single runs it was clearly better at changing existing parts (0.706 against 0.621) and slightly worse at new ones (0.596 against 0.631) than the same model without it.
  - Claude's 3D Builds page: a model the user can turn, resize and export in the browser. Its language, Partdown, joins parts at named points and keeps checks inside the file. Use it only after the sketch is approved.
  - `augura`: reads a STEP file and reports overhangs, thin walls, tipping and the best print direction.
- **Fallback:** generate the model in the sandbox with CadQuery (`pip install cadquery --break-system-packages`) or OpenSCAD, export STEP/STL, and present the files. Say which tool made them.
- Never describe a model as built, checked or printable if the tool failed or the checks were not run.

### 5. Model parametrically, skeleton first
- Follow "Order of work in the CAD program" in `references/design-rules.md`. This list adds what matters when a script or an MCP builds the model.
- One parameter block at the top (mm, degrees). Every dimension derives from it, including clearances (`CLR_SLIDE = 0.3`, `CLR_PRESS = 0.1`), so a fit that fails on the first print is a one-number change.
- **Give each main size an allowed range and write the limits into the script** (`assert 50 <= width <= 150`, thinnest wall, outside size, one solid). A later change that breaks the design then stops with a message instead of giving a bad part.
- **Main form first.** Name what the body is: plate, thin shell, turned part, open frame or solid block. Build that alone and compare front, side and top with the approved sketch before adding holes and ribs. If the form is wrong, rebuild it. Do not patch it with cuts and rounded edges.
- **One feature at a time, and measure after each.** If volume and number of faces did not change, the cut or join silently failed. Save a copy before rounding edges, hollowing or blending. Let joined solids overlap slightly, because faces that only touch often do not fuse.
- **Name the points where parts meet** ("under the screw head", "top of the washer", "servo axis") and place parts in the assembly by joining those points, not by typed coordinates. A part can then be redrawn completely and still fits while its meeting points stay. After each change, check whether a meeting point moved.
- One function per part, each returning a solid, modelled **in its print orientation** (largest flat face down, no supports where avoidable). Build a separate assembly document by placing copies.
- Model the hardware that matters as dummy solids (servo body, horn, screws, box) so interference and range-of-motion checks are real. Do not draw standard hardware by hand if a library has it. Library screws usually have no thread, so a screw overlaps its nut or insert on purpose: list that pair as intended. Library bearings are often one block that does not turn.
- Name objects clearly; keep the script in the project so a later change re-runs it.
- Servo interfaces: pocket from caliper data, a pocket for the bundled horn (never a printed spline), far-side bushing or bearing so the servo shaft carries torque only.

### 6. Verify before exporting
Run these and report the numbers (see the snippets in `freecad-mcp-scripting.md`):
1. Bounding box of the assembly inside the envelope, in the *worst* pose (arm extended, jaws open).
2. Mass estimate from volume, compared with the budget.
3. Interference: pairwise common volume of parts that should not touch is about zero. Then slide each part in along its assembly path, in build order, and push a driver-sized cylinder to every screw.
4. Range-of-motion sweep: step the joint angle through its full range and re-check interference and envelope at each step.
5. Minimum wall thickness and hole sizes against `fdm-design-rules.md`.
6. Screenshots from at least three views, plus one cut through the joint or the inside.
7. Hole audit against the fastener standard (nominal, oversize and the plastic around each hole: 1.2 mm for plain holes, 1.6 mm for M3 inserts) and a +-3 deg servo-error sweep at every key pose (see `references/freecad-mcp-scripting.md` section 10).
8. Print-orientation analysis per part (overhang area from the mesh) before choosing supports.
9. Body count: each printed part is one solid. A floating tab looks fine in a picture.
10. Resize test: change each main size by about 20% both ways and each count by one, rebuild, confirm that holes, rounded edges and neighbouring parts follow, then change it back. Draw important corner radii in the sketch, because edge-based fillets often break when the model changes.
11. Re-open the exported STEP or STL and compare its size and volume with the model.
12. Run the motion and assembly checks again after adding any part, cable or gripper. Old joint limits no longer count.

13. **Asked against built.** Go down the approved size table and the list of features, and put the value measured on the finished model beside each row. Count the features as well: 4 holes asked, 4 found, on the right spacing. Volume and pictures hide a missing hole. Recount after rounding edges, because that can shorten a hole or remove an edge.
14. **Will it print?** The balance point lies above the area that touches the bed. Suggest a brim if that area is under about 50 mm2, or if the height is more than 6 times the square root of the area. No wall is thinner than two nozzle widths. These limits are augura's starting values, not test results.

If a check fails, write down the difference in numbers, fix that one thing and run the affected checks again. After two failed repairs of the same spot, build that feature another way.

For each row say how you know it: measured on the model, found by a feature search, calculated, or cannot be checked here (real strength, wear, grip). Report each check as pass, fail or not checked. A check that relies on an estimated or placeholder size is "not checked", never a pass.

### 7. Export and hand over
STEP for the assembly, one STL per printed part in print orientation, the source script and `.FCStd`, plus a short build sheet: material, layer height, walls, infill, orientation, supports, hardware list (screws, pins, pads) and tolerance assumptions. Save the files where the user can open them, and tell them the folder. In the Claude app, use `/mnt/user-data/outputs/` and `present_files`.

**A drawing has a purpose, so check it for that one.** For the user's approval it needs the shape and every size. For a workshop (CNC, laser, turning) it also needs material, general tolerance, fits, threads and surface finish. For inspection it needs the reference faces too. Mark anything the user has not decided as "not specified"; never invent it. Make the drawing again from the final model after every change, so the two cannot disagree.

### Changing a part that already exists
1. Measure the old part first: outside size, volume, and every hole with its position. Check that it is one sound solid. If it is broken, repair it before the change, as a separate step.
2. Ask what must stay the same, usually the mounting holes and the faces that meet other parts.
3. Change the named size or the one feature in the source, never the exported STEP or STL if a source exists.
4. Compare old and new. Only the requested feature may differ. If more volume disappeared than the feature had, the cut was too wide: remove that exact face or edge instead. In one test a wide cut took away 13 times the volume of the rounded edge it was meant to remove.

### 8. Close the loop with a printed test
First prints are tolerance tests. If a part does not fit, ask where it touches and for a caliper reading there before changing anything. Print a small coupon (slider slot, pin hole, servo pocket) before the full part, measure it, and update the clearance constants. For a critical fit, print a ladder of sizes with each size written on the piece, and let the user choose by hand. For a change to a large part, print only the changed area. Record what the printer actually achieved, since the next design should use that number. Weigh the print and compare it with the model, and test a loaded joint many times, not once.

**After every real job, learn from it.** Ask what did not fit, broke or was annoying. Write each one as a row for the mistakes table (what went wrong, why, what to do instead) and offer to add it to this skill. Mark whether the cause was measured or is your reading. A correction the user made to a sketch counts too: ask yourself which question would have avoided it, and offer to add that question to Stage B or E.

## Robot arm knowledge (summary)

For gripper, arm and lift tasks read `references/robot-arm/README.md` first. It holds the starting choices for a light servo pick arm and points to the sizing and joint notes.

Work in this order: try the motion and the collisions in a flat Python model before CAD. Build every part in one pose and move groups with one Placement each. List the overlaps that are meant to be there. Check every hole against its standard. Pick the print direction from the mesh. Repeat every pose with 3 degrees of servo error.

## Five- and six-axis servo arms

For a desktop arm with a turning base and a wrist. The ask-first stages still apply; agree object weight and reach before anything else.

- **Joints:** J1 base turn, J2 shoulder, J3 elbow, J4 forearm roll, J5 wrist tilt, J6 tool roll. The gripper is an extra motor and is not an axis, so an arm sold as "6 servos" is usually 5 axes plus a gripper. Ask which one the user needs.
- **Make the J4, J5 and J6 axes cross at one point.** The joint angles for a hand position can then be calculated exactly.
- **Spacing to start from (MG996R for J1-J3, MG90S for J4-J6):** table to J2 100-115 mm, J2 to J3 74-80 mm, J3 to J5 86-100 mm, J5 to grip point about 125-130 mm. A link cannot be shorter than the servo lying in it plus the swing of the next yoke.
- **The shoulder decides the payload.** In a practice model with 292 mm reach and estimated weights, an MG996R used 34% of its 4.8 V stall torque with an empty gripper and 50% with 50 g. Calculate J2, J3 and J5 with the arm straight out before drawing parts, and again with real part weights.
- **Tilting joints:** servo inside one link, U-shaped yoke on the next, horn on one side and a pivot screw in a bearing or sleeve on the other. Make the pivot side a bolt-on cap, or the yoke cannot go over the servo.
- **Rolling joints:** servo upright inside a ring or bearing that takes the side load, so the shaft only turns.
- **Build all parts in one pose, arm straight up,** each drawn around its joint axis, one group per moving link.
- **Check assembly as well as motion:** slide every servo out of its pocket, push a driver-sized cylinder to every horn screw, slide each yoke on. Then turn each joint until something touches, and test at least 1,000 random poses for self-collision and for hitting the table. Clear single joints do not prove clear combinations.
- **Quote two angle ranges:** what the servo turns, and what the arm clears.
- **Check the licence of any reference model first.** Do not open files marked "No AI"; use openly licensed arms such as RoboArm6 (servos) or Thor (steppers).

## Rules from real designs

Before Stage E, read the parts of `references/design-rules.md` that fit the job: common sizes, fits, joining, joints, arms, printed shapes, gears, chassis, grippers and files. `references/design-thinking-examples.md` walks three requests through the thinking steps.

## Common failure modes
- Hole and slot sizes copied from the nominal part with no clearance - FDM holes come out 0.1-0.3 mm small.
- Servo pocket made to catalogue size while the real servo is a different clone.
- Arm length or width checked only when folded, then breaking the competition envelope when reaching.
- Mass added at the far end of a lever, which costs servo torque and shifts the centre of gravity.
- Force-fit design that relies on printed threads or thin walls for load.
- Stalling a hobby servo against an object: it heats, draws current and browns out the logic rail.
- Printing a spline or hanging load on the servo shaft; printing pins vertically; dense infill instead of more perimeters.
- Presenting estimates (mass, torque margin) as if they were measured.
- Resetting an object's `Placement` to identity when the shape's position lives in its Location (the part jumps to the origin); bake with `transformGeometry` instead.
- A servo-driver chip with a loose oscillator (PCA9685, +-8%) for angles that matter: the poses shift by up to 11 deg. Use the MCU's crystal-timed PWM or calibrate.
- A pose that is collision-free at its nominal angle but not with +-3 deg of servo error; always sweep the error band.
- A firmware sequence that moves servos independently, so the real path is not the straight line that was checked.
- Mounting a ToF or switch without checking its cone against the arm head and flap in every pose.
- Designing around a placeholder servo box. One published arm did this, and no joint could be assembled after a 22-hour print.
- One estimated size among measured ones. That is the spot that will not fit.
- Saying "all checks passed" when a check never looked at the thing that was wrong.
- A valid, watertight model of the wrong shape. "Valid" says nothing about whether it is what the user asked for.
- Typing a number from one result into the next step. Read it from the model in code.
- A robot that ends up too heavy for its servos, because nobody set a weight budget before drawing.
- Mixing up left and right or up and down. Name directions by a visible face, such as "the side with the USB plug".