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

## Changed after the sketch

- The gripper plate is 124 mm wide, not 112, and the fixed jaw is a separate part, so every part prints flat or on one edge.
- The grip servo sits 1.3 mm further back, to leave enough plastic around its horn.

Not done: a printed fit test, strength, balance on the robot, cable routing, and whether the arm blocks the distance sensors.
