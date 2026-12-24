# Research Survey - what others built, and what to take from it

Gathered September 2026 from GitHub, GrabCAD, MakerWorld, RobotShop, university theses, build logs and vendor notes. It covers line followers that pick and place, and small servo grippers and arms. Many hobby pages give no numbers; where numbers come from vendor listings they vary by batch, so they are marked.

> Arms built around SG90/MG90S servos (structure, joints, saving weight, calibration, failures) are in `sg90-arm-design-patterns.md`.

## Contents
1. Line followers that carry a gripper
2. Printable gripper mechanisms
3. Lift mechanisms and parallelogram arms
4. Grip mechanics and pads
5. Servos
6. Lessons
7. Gaps and cautions

## 1. Line followers that carry a gripper

| Build | What it does | Take-away |
|---|---|---|
| Pick and Place Bot, maanvisingh/Mini_Projects (GitHub) | Line follower on 4 omni wheels, follows a line to the pick location, an ultrasonic sensor triggers the gripper, returns and drops the box. Uses a 3-servo, 3-DOF arm | The trigger-by-distance-sensor pattern is standard. Three joints is more than the task needs |
| PICKER, RobotShop community (2014) | Line follower with 3 line sensors plus 1 extra sensor at the hand to spot an obstacle; two mini servos, one for the hand and one for the arm; picks and drops the object in a wagon | Proof that **two servos (grip + arm)** is enough for a line-following pick task |
| LINE_FOLLOWER_ROBOT, ShahdOsmann (GitHub) | Arm with a grip and a wrist driven by two servos; stops at a black square | Same two-servo idea; a black square marks the stop |
| Autonomous line follower that picks and drops objects, Kenyatta University thesis (2019) | Arduino robot with line tracking, arm and gripper; completed pick and drop | The thesis recommends better steering management - a reminder that the arm work stands or falls with reliable line following and stopping |
| Mobile manipulator for pick-and-place, UACJ (2021) | Line follower plus a 3-DOF arm | Academic version of the same concept |
| "Adding sensors to the LFR", element14 Arty S7 project | 3D printed gripper on an MG995 servo, driven by an FPGA PWM module | MG995 is a large servo (heavy); fine for a demo, too heavy for a very light arm |
| GrabCAD line-follower/gripper models (e.g. "Line Follower + Gripper Robot", "4 wheel drive robot with gripper" using two rack-and-pinion mechanisms for the parallel arms and the lift) | CAD files you can inspect | Rack-and-pinion is a common choice for both the jaws and lifting |

## 2. Printable gripper mechanisms

| Source | Mechanism | Take-away |
|---|---|---|
| MakerWorld "Rack, pinion / gear & bracket for SG90 servo (7 cm)" | 110 mm rack, module 2, 20-tooth pinion of 40 mm pitch diameter with a spline bore for the SG90 shaft and an M2 set screw; rail with dovetail; servo bracket for a 22.5 mm body; printed at 0.2 mm layers, 2 walls, 15% infill in PLA | A proven printed rack-and-pinion for SG90-size servos and a good reference for spline bore, set screw and print settings |
| GrabCAD "3-D Printed Servo Gripper V0.8" (Gabe Bentz) | Micro-servo gripper; the author notes it is functional but not perfectly fitted to the servo | **Servo fit is the classic failure**: measure the servo, print a pocket test |
| GrabCAD "3-D Printable Robot Gripper" (same author) | Micro-servo gripper with fingers pulled by fishing line | A tendon-driven finger is very light but not stiff or self-centering |
| wq13552463699/3D_Printed_2_Fingers_Gripper (GitHub) | 3D-printed two-finger parallel gripper driven by one servo, with a calibration script to find the open and closed limits | Calibrate the open and closed limits every time you remount it. Build the calibration into the robot's menu |
| Three-finger adaptive gripper built in Fusion 360 (Electronic Wings) | Articulated fingers, one servo, SG90 | Adaptive fingers suit irregular objects; a rigid box does not need them |
| Orion Robots, PiWars 2024 "grab and lift" | Designed in FreeCAD: upper arm with servo horn pocket, bearing on the opposite side, captive nuts; gripper started as sketches and Lego, ended as a **parallelogram gripper** so the servo shaft could be decoupled from the jaw joints and the gripper made wide enough | Real FreeCAD workflow with lessons: they misread radius vs diameter and reprinted; use captive nuts; prototype mechanisms cheaply before CAD |
| University of Texas RMD wiki | Two 4-bar parallelogram linkages moving the claws together, joined by two gears, driven by a servo; a shorter drive link adds mechanical advantage but makes the claws rotate inward | If you want linkage-based parallel jaws, keep the geometry a true parallelogram; do not trade parallel motion for leverage |
| Zbotic gripper guide | Compares parallel-jaw and angular-jaw grippers: parallel gives self-centering and consistent force across the stroke, needs more complexity (rack and pinion or screw); angular is compact and simple but force varies with angle | Supports choosing parallel jaws for a rigid, flat-sided box |

## 3. Lift mechanisms and parallelogram arms

| Source | Take-away |
|---|---|
| Lynxmotion LSS 3-DoF arm | The four-bar design keeps the end effector parallel to the surface and offloads joint weight to the base. Its mini parallel gripper uses a micro RC servo, acrylic and foam to stay light and opens 40 mm, so check the stroke against your object |
| AGDC garbage-collection robot paper (arXiv 1908.05849) | Elbow servo mounted on the base plate so the shoulder servo does not carry its weight; four-link parallelogram keeps the gripper parallel to the ground; gripper closed by a servo-turned bolt and nut |
| Master's thesis, parallelogram-structure 4-DOF arm (Isfahan University of Technology) | Actuators on the base plus four-bar linkages make the arm very light, cut inertia, and keep the tool angle constant purely mechanically |

## 4. Grip mechanics and pads

- Parker's gripper catalogue: typical friction-grip coefficient 0.2-0.4; a friction grip can need several times the force of an encompassing (cradling) grip; suggested safety factor of 4 for friction grips.
- A 2021 paper on robot jaws (MM Science Journal): PLA has a low friction coefficient against many workpieces, and flexible printed inserts increase friction.
- "Grasp EveryThing" gripper paper (arXiv 2505.09771): two flat fingers form only two contact patches and resist torque roughly in proportion to finger width, so wider pads resist box rotation better.
- Firgelli gripper calculator: with two identical friction contacts each normal force must be at least payload weight divided by twice the friction coefficient (the same formula used in `mechanics.md`).

## 5. Servos

| Servo | Mass | Size (mm) | Stall torque | Notes |
|---|---|---|---|---|
| SG90 (Tower Pro datasheet) | 9 g | about 23 x 12 x 29 (varies 22.2-23.1 x 11.8-12.2 x 29-31 by vendor) | 1.8 kgf*cm at 4.8 V | Nylon gears; 0.1 s/60 deg; pulse width about 500-2400 us; 4.8 V nominal. **Some clone listings give 1.2 kgf*cm at 4.8 V and 1.6 at 6 V** |
| MG90S (multiple vendors) | 13.4 g | 22.8 x 12.2 x 28.5 | 1.8 kgf*cm at 4.8 V, 2.2 kgf*cm at 6 V | Metal gears; 0.10 s/60 deg at 4.8 V, 0.08 s at 6 V; 4.8-6 V. Listings for the same name vary in weight and quality, so weigh and measure yours |

Design to the pessimistic number, weigh and measure the actual parts before modelling, and prefer metal gears where the servo takes shocks (the lift).

## 6. Lessons

1. Force is rarely the hard part with a light object. A 20 g box needs well under 1 N per pad; alignment, weight and servo fit are what fail in real builds.
2. Two-servo pick arms are normal on line followers (PICKER, ShahdOsmann); add a joint only when the job needs it.
3. A parallelogram lift keeps the object level without a wrist.
4. For an object of one fixed size the stroke is small, so use a small pinion for more force and finer angular resolution.
5. Calibrate open and closed limits from the robot's own menu; do not hard-code angles.
6. Measure the servo you actually have (Orion's radius/diameter mistake, GrabCAD's "not quite perfectly fitted").
7. Use soft pads and wide pads.
8. Prototype the mechanism cheaply (cardboard, Lego, a quick print) before committing to a full CAD model.

## 7. Gaps and cautions

- Vendor numbers (servo torque, weight, size) are inconsistent; treat them as ranges.
- Several sources are hobby pages with no measured data. The quantitative claims used in this skill come from Parker, the servo datasheets, the printing guides and the calculator, not from those pages.
- Rules differ on whether a carried object counts toward a robot's size limit; ask.

## Source links (as found)
- https://github.com/maanvisingh/Mini_Projects
- https://community.robotshop.com/robots/show/picker-line-follower-robot-collects-obstacles
- https://github.com/ShahdOsmann/LINE_FOLLOWER_ROBOT
- https://ir-library.ku.ac.ke/handle/123456789/19946
- https://cathi.uacj.mx/handle/20.500.11961/19137
- https://community.element14.com/technologies/fpga-group/b/blog/posts/build-a-project-with-the-arty-s7---line-follower-robot-part-6---adding-sensors-to-the-lfr-summary
- https://grabcad.com/gabe.bentz-2/models
- https://makerworld.com/models/2761683
- https://github.com/wq13552463699/3D_Printed_2_Fingers_Gripper
- https://www.electronicwings.com/users/DhirendraGundre/projects/6487/intelligent-robotic-arm-for-precision-handling-and-automation
- https://www.orionrobots.co.uk/2024/04/13/13-piwars-2024-grab-and-lift-mechanism.html
- https://cloud.wikis.utexas.edu/wiki/spaces/RMD/pages/51081702/Analysis
- https://zbotic.in/gripper-mechanism-parallel-angular-jaw-actuators/
- https://wiki.lynxmotion.com/info/wiki/lynxmotion/view/ses-v2/ses-v2-arms/lss-3-dof-arm/
- https://arxiv.org/pdf/1908.05849
- https://thesis.iut.ac.ir/node/29045
- https://parker.com/parkerimages/automation/cat/English/1835cint.pdf
- https://mmscience.eu/journal/issues/december-2021/articles/analysis-of-increasing-the-friction-force-of-the-robot-jaws-by-adding-3d-printed-flexible-inserts/download
- https://arxiv.org/pdf/2505.09771
- https://www.firgelliauto.com/pages/robot-gripper-actuator-calculator
- https://components101.com/motors/mg90s-metal-gear-servo-motor
- https://bit.nkust.edu.tw/~csshieh/teach/111A/mc/datasheet/SG90.pdf
- FreeCAD scripting reference used for the API notes: github/awesome-copilot, skills/freecad-scripts
