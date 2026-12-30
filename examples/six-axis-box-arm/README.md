# Test: a six-axis arm for cardboard boxes, as a one-third model

A second test of this repository on a real request: *a large, professional six-axis arm that lifts cardboard boxes of
30 to 36 cm, without the six joints using up the lifting strength*. The full-size arm exists as a sketch. A one-third
model of it was built in SolidCraft. **It is a computer model only. Nothing has been printed, assembled or load-tested.**

| Front | Back |
|:---:|:---:|
| <img src="5-arm-front.png" alt="The arm from the front: white base, orange lower arm, white forearm, black gripper with four suction cups" width="420"> | <img src="6-arm-back.png" alt="The arm from behind, with the dark motor covers behind the elbow" width="360"> |
| **Carrying the 12 cm test box** | **Taken apart** |
| <img src="10-holding-the-box.png" alt="The arm leaning forward and holding a box level" width="420"> | <img src="9-taken-apart.png" alt="The arm split into base, turning body, lower arm, elbow, forearm, wrist, gripper and struts" width="360"> |

More views: [side, front, back and top](7-four-sides.png), [see-through](8-see-through.png),
[the SolidCraft window](11-solidcraft-window.png).

## The small model in numbers

| | |
|---|---|
| Scale and reach | One third, 394 mm from the base centre to the wrist |
| Load | A 120 mm box of up to 50 g |
| Motors | 3 large servos (DS3225 type) for base, shoulder and elbow, 3 small MG90S for the wrist |
| Joint ranges | Base ±135°, shoulder 0 to 85°, elbow -80 to 75°, the three wrist joints ±90° |
| Parts | 34 printed parts and a fit-test plate, meant for PETG |

## How the design was made

### 1. First idea, rejected

<img src="1-first-idea-rejected.png" alt="Line art of a tall mast with a counterweight and a flat folding arm" width="560">

The thinking: every joint that has to hold weight costs lifting strength. So a tall mast with a counterweight carried the
weight, and most joints only turned flat. It worked on paper, but it was turned down as too basic. The request was for
something that looks and moves like a real factory arm.

### 2. Factory-style arm, approved

<img src="2-line-art-full-size.png" alt="Line art of the full-size industrial arm with its six joints numbered" width="560">

The same problem, answered in the way factory arms do it:

- **The wrist motors sit behind the elbow.** They balance the forearm instead of hanging at its end.
- **Two struts push back at the shoulder.** They carry part of the weight, so the shoulder motor does not have to.
- **The lower arm is a fork.** Shoulder and elbow are held on both sides, not from one.

### 3. Every size on paper

[The small model with its sizes](3-small-model-sketch.png) and the [size list](4-small-model-sizes.png) were approved before
any 3D work. Drawing it to size already found five mistakes:

| Mistake in the first drawing | Change |
|---|---|
| The wrist shafts ran side by side and would jam when the forearm rolls | They run one inside the other |
| The base gearbox was solid, with no way through for the cables | A hollow one |
| The struts were too short for the full lean | Their lower pivot was moved |
| The forearm fork blocked the wrist from bending | Fork cut back |
| The neck of the wrist overlapped the fork | Reshaped |

### 4. The 3D model

The small model could not copy everything. Its three wrist servos are too large to sit behind the elbow, so they sit inside
the elbow, the forearm and the wrist. The dark boxes behind the elbow and on the joints are **empty covers**, there for the look.

<img src="8-see-through.png" alt="See-through view: blue servos, grey bearings and the springs inside the struts" width="460">

## Part by part

Pictures in one row are not to the same scale.

### Base

<img src="parts/1-base.png" alt="Base plate, tower, servo frame, bearing clamp and clip ring" width="720">

- **Base plate:** 140 x 140 x 6 mm. It comes off, so the tower can be opened from below.
- **Tower:** a hollow ribbed cone around the base servo. The box at the back is for the connector.
- **J1 servo frame:** the base servo screws to it. Its four notches let it pass the screw feet inside the tower.
- **J1 bearing clamp:** holds the large bearing in from below.
- **J1 clip ring:** screws to the turning body and stops it lifting off. The two slots are for cables.

### Turning body

<img src="parts/2-turning-body.png" alt="Turning body and its side cover" width="520">

- **Turning body:** carries the shoulder servo, and the axle in front for the struts.
- **Cover:** opens the side for the wiring and the shoulder bolt.

### Lower arm

<img src="parts/3-lower-arm.png" alt="Two arm plates, cross piece and four round covers" width="820">

- **Left plate:** the servo side, with a pocket for each servo horn.
- **Right plate:** the bearing side. Together the plates hold each joint from both sides.
- **Cross piece:** ties the two plates together. It is separate so that the plates can go on from each side.
- **Four covers:** thin lids. Two of them carry an empty motor shape.

### Elbow

<img src="parts/4-elbow.png" alt="Elbow housing, rear ring with three motor shapes, and front bearing cap" width="640">

- **Elbow housing:** holds the elbow servo across the arm and the forearm servo along it.
- **Rear ring:** three empty motor shapes, with walls of only 1.2 mm because every gram here loads the shoulder.
- **J4 bearing cap:** comes off, so the servo and bearing can go in from the front. The curved pockets save weight.

### Forearm

<img src="parts/5-forearm.png" alt="Forearm, pivot cap, belt cover and two belt pulleys" width="640">

- **Forearm:** a hollow ribbed cone that ends in a fork for the wrist.
- **J5 pivot cap:** a pin that screws on, so the wrist can be put in.
- **Two pulleys and a belt cover:** a belt bends the wrist. The pulleys are printed so that one can hold the servo horn.

### Wrist and gripper

<img src="parts/6-wrist-and-gripper.png" alt="Two wrist halves, tool flange and gripper plate" width="820">

- **Two wrist halves:** they close around the last servo and its bearing.
- **Tool flange:** turned by that servo. The gripper screws to it.
- **Gripper:** an 80 x 80 mm plate for four suction cups. Its four windows save weight.

### Struts

<img src="parts/7-struts.png" alt="Strut tube, rod, collar, piston and the whole strut with a see-through tube" width="900">

- **Tube, rod, collar and piston,** one set on each side. A spring inside pushes the arm back as it leans forward.
  The plain grey cylinder in the last picture stands in for the spring.

### Fit test

<img src="parts/8-fit-test.png" alt="Flat plate with pockets for servos, a horn, bearings and screws" width="240">

- **Fit test:** the first thing to print. It has one pocket of each kind, to try with the real servos, horn and bearings.

## What went wrong

**In the design**

| Problem | How it was found | What was done | Now |
|---|---|---|---|
| Much too heavy: 833 g above the shoulder with the box, against an estimate of 460 g | First weighing of the 3D parts | Windows, pockets and thinner covers | 782 g. **Still over** |
| The shoulder servo would work at about two thirds of its maximum. The aim was about 40% | Load worked out for every lean angle | The struts were only for show. They became real spring struts | 37%, or 43% when speeding up, on paper |
| The base servo's long horn did not fit inside the bearing | Working out the base | A round horn, 24 mm across | Size assumed, not measured |
| The first gripper windows cut the plate loose from its centre | A later weighing came out 8.8 g short | New windows that leave four arms | Solved |
| The air hose touched a servo when the forearm rolled, and after moving it cut into the forearm wall | Turning the joint step by step | Hose moved 0.6 mm and its hole made longer | Solved for the short piece in the model |
| The base servo frame would catch on the tower's screw feet on its way in | Planning how each part goes in | Four notches | Solved |
| A screwdriver rubbed the pockets of the shoulder and elbow servos | Testing the path of the tool | Pockets 0.3 mm longer at each end | Solved |
| Walls of only 0.6 mm in the clip ring and 0.75 mm in the gripper | Measuring 1,500 points on each part | Smaller centre holes | 1.6 and 1.2 mm |
| Arm plates, elbow ring and bearing cap came out with loose pieces, and the elbow ran into the bearing cap | Warnings and part volumes | Cutting shapes redrawn | Every printed part is one closed solid |

**With the checks and tools**

| Problem | What was done |
|---|---|
| Four of the six joints turned backwards, so the first collision results were wrong | Each joint was moved and its direction measured. Four were flipped, and the checks were run again |
| "No collisions" could also mean that the check saw nothing | A part was moved into another on purpose. The check reported it |
| The first wall check gave the same 0.6 mm for every part | A new check, on each part's own surface |
| The check for sliding parts in gave empty answers when joints were present | A copy without joints, moved in 15 small steps |
| Automatic print directions stood some parts on almost nothing | Directions set by hand for 18 parts |
| For a while nothing appeared in the SolidCraft window, because the model was being built outside it | Finished steps were opened in the window |

## Results

| Check | Result |
|---|---|
| Parts overlapping when the arm stands straight | None |
| Each joint turned through its range | The arm stays clear of itself in the positions tested |
| The box, with the arm upright and the wrist straight | **It touches the turning body** with the elbow 70° down or more. It is clear at 55° |
| 18 mixed positions | Clear, apart from the same box contact. The struts were left out where the base was turned |
| Shoulder load at worst, with the box | 9.0 of 24.5 kg·cm with the springs, 15.6 without them |
| Servos, bearings and main parts slide into place | 25 of 25 paths clear |
| Printed parts closed and in one piece | 35 of 35, the fit test included |

After the last two small changes, to the clip ring and the gripper hole, the forearm roll and the 18 mixed positions were not run again.

## Still open

- **Real sizes.** All servo, horn and bearing sizes come from published drawings or are assumed. The fit test comes first.
- **Strength of the printed parts.** Not checked.
- **The springs.** 0.6 mm wire, 7 mm outside, 66 mm long, 25 coils. This is a calculated size, and no seller has been looked for.
- **Weight,** still well over the first estimate.
- **Thin places** below the 2.4 and 3 mm targets: 0.75 mm at the wrist bearing lips, 1.05 mm on the strut collar, and up to about 2 mm in small spots elsewhere.
- **Printing the turning body.** It has almost no flat face, so it needs a brim and a lot of support. The arm plates are 221 mm long and must lie diagonally on a 220 mm bed.
- **The struts do not follow the arm** when you move the joints in SolidCraft. For the picture with the box they were placed by hand, at the length and angle worked out for that position.
- **Cables, hose and vacuum.** Only a short straight piece of hose is modelled.
