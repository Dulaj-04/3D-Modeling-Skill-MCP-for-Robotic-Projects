# Worked examples of the thinking steps

Three requests, walked through "What to settle, in this order". They are paper exercises: nothing here was built. Servo figures are catalogue values and still need the datasheet check. The design names are in the study log with their links.

## 1. "I need a forearm for my servo arm"

1. **Job:** hold a 60 g gripper and a 100 g load, 200 mm from the elbow, slowly.
2. **Driver:** elbow torque. Everything out there is paid for at the elbow.
3. **Fixed:** the elbow servo (MG996R, catalogue stall about 9.4 kg cm at 4.8 V), its horn, the gripper's screws.
4. **Force:** worst pose is straight out. Load and gripper 0.16 kg x 20 cm = 3.2. A 40 g link acts at its middle, 0.04 x 10 = 0.4. Together 3.6 kg cm. The limit is 40% of stall, 3.76. It passes, just.
5. **Layout:**
   - A: wrist servo at the tip. A 14 g servo adds 0.28, total 3.88. Over the limit.
   - B: no wrist, gripper fixed at one angle. Passes.
   - C: parallel bars keep the gripper level, no motor out there. The second bar must weigh less than about 15 g at mid-length to stay inside the limit.
   - Choose C if the load must stay level, otherwise B. Say so to the user, because it is their trade.
6. **Making:** two flat plates, printed lying down, spacers between them. The elbow gets a horn on one side and a bearing on the other (`roboarm6`, `SO-ARM100`).
7. **Adjust and test:** slot for the bar's end pivot. Print the horn pocket alone first. Servo play of 1 degree would be 3.5 mm at the grip point: ask whether that is acceptable before anything else is drawn.
8. **Shape:** wide at the elbow and at the gripper screws, narrow between, windows in the middle (`I2RT YAM`).

**What the steps caught:** the usual first idea, a small servo at the wrist, does not pass. That is a one-line sum before any CAD.

## 2. "Make a gripper that picks up a box"

1. **Job:** ask for box width, weight, surface, and how the robot finds it. Say 40 mm, 50 g, card.
2. **Driver:** how exactly the robot arrives. If it stops within 10 mm either way, the jaws must reach further than the box is wide.
3. **Fixed:** servo, box, height of the box above the floor, size limit with jaws open.
4. **Force:** for a two-sided grip the squeeze is weight divided by twice the friction. 50 g with friction 0.4 needs about 63 g on each side, times 3 for bumps: about 190 g. At a 60 mm finger that is 1.1 kg cm, too much for 40% of a 1.8 kg cm micro servo (0.72).
5. **Layout:**
   - A: one moving finger, 60 mm. Fails on torque unless the finger is about 38 mm or less.
   - B: two racks and one pinion (`Open-Gripper-mini`). The pinion's radius is the lever, for example 8 mm, so the same squeeze on both racks needs about 0.3 kg cm. Stroke is limited by the pinion's turn: 180 degrees gives 25 mm on each side.
   - C: soft pads. Friction 0.8 halves the squeeze, and A then passes at 60 mm with little to spare.
   - Choose A with soft pads and a shorter finger for the fewest parts. Choose B if the box must be centred.
6. **Making:** finger printed flat, pivot between two plates, end stop in the model.
7. **Adjust and test:** pad on a separate slip-on tip. Test the friction with the real box and a kitchen scale first, because the whole choice rests on it.
8. **Shape:** thick at the finger root, thin at the tip.

**What the steps caught:** pad material decides the mechanism, so it is asked and tested before the jaws are drawn.

## 3. "I need a box for my ESP32 and a sensor"

1. **Job:** hold and protect, open to reach the USB plug and to change the battery.
2. **Driver:** the side that must open. The plugs and hands decide more than the board does.
3. **Fixed:** the exact board, the plug with its bent cable, battery, sensor face, mounting surface. Place the biggest first.
4. **Force:** small. The hits are a drop on a corner and somebody pulling the cable.
5. **Layout:** A: lid on top with four screws. B: tub with the board on a slide-in carrier, so the board comes out in one piece (`Autonomous-10th-Scale-RC-Car`, `Roam-E`). Choose B when the board will be changed or reflashed often, A when it is closed for good.
6. **Making:** floor on the bed, open side up, no supports. The lid has a step inside the wall, so it centres itself. Antenna side stays free of metal and screws.
7. **Adjust and test:** print a 10 mm high slice with the plug opening and the board posts first.
8. **Shape:** walls in whole line widths. Cable gets a clamp, so a pull never reaches the plug.

**What the steps caught:** plug length and hand room, which a box drawn round the bare board always misses.
