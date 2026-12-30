# Test: a simple pick-and-place arm

A test of this repository on a real request: *a simple robot arm with small servos that picks up a box and puts it in
the right place*. It went from questions to a finished 3D model. **Nothing has been printed or tested on a robot yet.**

Two MG90S servos: one lifts two equal links, so the box stays level, and one closes a sliding jaw through a gear.

| Front | Back |
|:---:|:---:|
| <img src="3-arm-front.png" alt="The arm from the front: green gripper plate, yellow jaws with black pads" width="420"> | <img src="4-arm-back.png" alt="The arm from behind: blue tower, orange links, two dark servos" width="420"> |
| **Side** | **In SolidCraft** |
| <img src="5-arm-side.png" alt="The arm from the side, lowered" width="420"> | <img src="6-solidcraft-window.png" alt="The same design open in the SolidCraft window" width="300"> |

## The steps

1. **Line art,** sent with the questions: "is this what you mean?"

   <img src="1-line-art.png" alt="Plain line drawing of the arm on the robot" width="600">
2. **Detailed sketch** with every size, approved before any 3D: [whole arm](2-detailed-sketch-1.png),
   [cuts and parts](2-detailed-sketch-2.png), [size table and checks](2-detailed-sketch-3.png).
3. **3D model,** built after a clear "build it".

## What did which job

| Tool | Used for |
|---|---|
| The skill, `skills/3d-modeling` | The order of work: questions, line art, sizes, sketch, approval, model, checks |
| This repository's MCP server | `design_brief`, `check_sheet` and `study_file`, called on the finished design. Before the model, the same size check was run straight from its Python code, not through the server |
| SolidCraft's MCP server | All of the 3D modelling, the collision checks and the arm pictures |

## Results

| Check | Result |
|---|---|
| `check_sheet`, 37 items | 29 pass, 2 warnings, 2 not checked, **4 fail** |
| `study_file` on the gripper plate | One closed body, 4 mm wall, the typical wall in the study |
| Collisions, 28 positions of the lift and jaw | None inside the working range. The printed stops touch at +38°, as planned |
| Longest with the box | 232.7 mm, limit 250. From CAD sizes, the robot was not measured |
| Exported parts read back | 10 of 10 closed, volume within 0.02% |
| Gripper weight | About 90 g estimated. **Missed the 60 g target** |
| Lift servo load | About 35% of the 1.8 kgf·cm rating, about 52% on a weak copy. The aim was 40% |

The 4 failures are all servo sizes: body length, body width, ear hole spacing and horn. They come from Tower Pro's page
and other makers' CAD files, and nobody has measured the real servo. The build went ahead with a small fit test
to print first.

The two warnings are the link length, which is a suggestion, and the 3.2 mm pivot holes, which are a tight fit for M3.

## Problems we met

**In the design.** All of these were found on paper or in the model, before any printing.

| Problem | How it was found | What was done |
|---|---|---|
| A single lifting lever carried the box to about 253 mm, past the 250 mm limit | Length worked out during the lift, not only at rest | Two equal links instead, 232.7 mm at most |
| The first line art put the grip servo where it could not fit, and a link touched the mount | Checking the drawing | Servo turned to face forward, links start 10° down |
| At 43° the gripper hit the distance sensor mount | Stepping through every lift angle | Highest position cut from 40° to 35°, with printed stops 3° beyond |
| M2 x 6 servo screws held too little plastic | Adding up the screw length | M2 x 8 |
| The 16 mm servo horn did not fit inside the 18 mm gear | Published horn sizes, found after the first sketch | Horn trimmed to 9.5 mm, held in a disc behind the gear |
| The approved sketch left only about 0.5 mm of plastic over that horn | Working out the 3D parts | Grip servo moved back 1.3 mm |
| The closed sliding jaw would have cut 1 mm into the box | Working out the 3D parts | Its base moved 2 mm outward |
| The sketch did not show how the grip servo's bracket joins the plate | Working out the 3D parts | Separate bracket on two posts |
| The plate and fixed jaw could not print flat as one piece | Choosing print directions | Two parts, and a wider plate |

**With the tools**

| Problem | What was done |
|---|---|
| Tower Pro does not publish the ear hole spacing or horn size, and other makers' files disagree (27.5 to 29 mm) | 28 mm used, marked as not confirmed, and a fit test made to print first |
| This repository's MCP server would not start: the PC had an older `mcp` package, and the server needs version 2 | Installed in its own Python environment, as `pyproject.toml` asks |
| SolidCraft's MCP server may only save into its own temporary folder | Files saved there, then copied to the project |

**Still open**

- The real servo's sizes. They are the 4 failures above.
- The gripper's weight, about 90 g against a 60 g target.

## Changed after the sketch

- The gripper plate is 124 mm wide, not 112, and the fixed jaw is a separate part, so every part prints flat or on one edge.
- The grip servo sits 1.3 mm further back, to leave enough plastic around its horn.

Not done: a printed fit test, strength, balance on the robot, cable routing, and whether the arm blocks the distance sensors.
