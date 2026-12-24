# Robot Arm Section - light pick arms for small mobile robots

For a small robot that must pick up, lift or carry a light object with hobby servos. The robot can often do the aiming, so the arm may need fewer joints than it seems. Desktop arms with five or six axes are covered in `../../SKILL.md`.

Nothing here was printed or tested by the author. It comes from reading other people's builds, and from CAD work and sums.

## Files in this section

| File | What it holds |
|---|---|
| `research-survey.md` | Line followers that carry grippers, printable gripper mechanisms, parallelogram lifts, grip mechanics and servo data, with links |
| `sg90-arm-design-patterns.md` | How SG90/MG90S arms are designed: layouts, joint loading, servo mounting, horns, saving weight, grippers, calibration and failures |
| `mechanics.md` | Formulas and rules of thumb: grip force, servo torque, linkages, stroke, ramp clearance, length, centre of gravity |
| `side-notes-power-equipment.md` | Servo power facts and a list of useful tools and supplies |
| `../../scripts/arm_calc.py` | Calculator for the formulas in `mechanics.md`, with your own sizes |
| `../../scripts/mass_budget.py` | Ranks parts by mass x distance from the lift axis, to show where saving weight pays |
| `../professional-practice.md` | Requirements sheet, skeleton modelling, tolerance stacks, review checklist |

## Starting choices (change them only with a reason)

1. **As few actuators as the job allows.** Every extra axis costs mass, wiring, calibration and a way to fail. One servo to lift and one to grip is often enough.
2. **Check the carried load against the size limit first.** A single lever swings the load forward as it lifts. If that breaks the limit, use two short links with both servos at the base, one of them driving through a crank and push-rod.
3. **Level the gripper only if the object needs it.** A parallelogram keeps it level without a wrist servo, but adds pivots, play and weight. A gripper bolted to the forearm is lighter and tilts by a few degrees.
4. **Pick the gripper by what matters most.** One moving jaw against a fixed one has the fewest parts. A rack and pinion centres the object and keeps the jaws parallel. A short lever between servo and pad gives more force and less error at the pad.
5. **Soft pads, 3 to 5 mm thick.** They turn servo error into squeeze and not into a lost grip. Command the jaw a few degrees past touching, never into a stall.
6. **Metal-gear servos where shocks arrive.** Design to the lowest torque figure found, and keep the steady load at or below about 40% of stall.
7. **The servo shaft carries turning force only.** Hold the far side of each loaded joint with a bushing or bearing. Put the bundled horn in a pocket, never print a spline.
8. **Steel bolt through a brass tube at the pivots,** so threads never rub on plastic.
9. **Hard stops in the plastic, and limits in firmware a few degrees inside them.** Run only the paths that were checked for collisions, with all servos arriving together.
10. **Servos get their own supply and slow, limited commands.** Drive them from a crystal-timed PWM.
11. **Save weight by moving mass to the axis and deleting parts.** Shape the links last, and weigh every part.
12. **Fold the arm to stow it.** A folded arm is lower than a raised one and sways less.

## Reading order for a new task
1. `mechanics.md` when sizing anything.
2. `sg90-arm-design-patterns.md` before drawing any joint, servo mount or gripper.
3. `research-survey.md` when the user asks why, or what others did.
4. `../professional-practice.md` for the requirements sheet and the review checklist.
5. Then the workflow in `../../SKILL.md` to model, check and export.
