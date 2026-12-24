# Mechanics - sizing a light pick arm

All formulas are reproduced by `scripts/arm_calc.py`. Units: mm, g, N, kgf*cm (1 kgf*cm = 0.0981 N*m) unless stated.

## Contents
1. Grip force
2. Jaw opening, stroke and pinion size
3. Parallelogram lift torque
4. Servo torque and current budget
5. Ramp clearance for the raised arm
6. Length budget and where the box sits
7. Centre of gravity and traction
8. Servo control and power
9. Worked example
10. More relations: crank and push-rod arm, rigid head, virtual-work torque, lever length at the jaw, servo PWM accuracy, pivot play

## 1. Grip force

Two friction contacts hold the box against gravity:

`N_min = F_load / (2 mu)`, with `F_load = m * sqrt(g^2 + a^2)` (weight plus peak acceleration seen by the box).

Use a safety factor of about 4 for friction grips (Parker). Friction coefficient: 0.2 for bare PLA (pessimistic), 0.2-0.4 typical, higher with TPU or rubber pads. An encompassing (cradling) grip needs far less force, so give the pads a shallow lip or a stop at the back if the rules allow.

Torque resistance of a two-pad grip scales with pad width, so use a pad at least 40 mm long along the box side and as tall as the box allows.

## 2. Jaw opening, stroke and pinion size

- Open gap = box width + 2 x side margin. Side margin is your alignment tolerance: the robot will arrive off-centre by some millimetres. 10 mm per side gives a 60 mm gap for a 40 mm box.
- Travel per jaw = (open gap - box width) / 2 + over-travel. With 10 mm margin and 2 mm over-travel that is 12 mm.
- Pinion rotation = travel / pinion pitch radius. A pitch radius of 8 mm needs about 86 degrees, comfortably inside a 180 degree servo, and gives a hard-stop margin.
- Force the servo can deliver at the jaws: `F = eff x T / (2 r)` for two racks on one pinion (each rack carries F, torque = 2 F r). A smaller pinion gives more force and finer angular resolution but weaker teeth; keep the module at 1-1.5 for a small printed rack.
- Add a lead-in chamfer (15-20 degrees) on the jaw fronts so the box slides to the centre when the jaws close.

## 3. Parallelogram lift torque

The coupler (the link carrying the gripper) translates without rotating, so the gripper stays level. Conservative torque about the servo axis with the arm horizontal:

`T = m_coupler g (L + x_com) + 2 m_link g (L / 2)`

- `L` link length pivot to pivot, `x_com` gripper centre of mass ahead of the coupler pivot, `m_coupler` gripper plus box, `m_link` one link.
- The real torque is a little lower because the idle link shares the load; use the conservative value.
- Keep T at or below about 40% of the pessimistic stall torque (1.2 kgf*cm for a generic SG90 clone). If it is higher: shorten the link, lighten the gripper, put a rubber band or a printed spring across the linkage to cancel part of the weight, or use a stronger servo.
- Mounting the lift servo on the chassis (not on the arm) is what makes this work: the arm carries only the gripper mass.

Pivot spacing on the coupler and base: the two pivots are 15-20 mm apart vertically. A wider vertical spacing stiffens the arm against sideways sag; a narrower one saves mass.

## 4. Servo torque and current budget

- Servo stall torque ratings are optimistic and vary by batch; design for 1.2 kgf*cm on an unbranded SG90 and 1.8 on an MG90S at 5 V.
- A hobby servo can draw hundreds of milliamps when moving and much more when stalled (measure it; do not rely on a guessed number). Never command a position the jaws cannot reach - a stalled servo heats and browns out the supply.
- Move slowly under load. A slew limit of about 60-120 degrees per second on the lift avoids current spikes and swinging the box.

## 5. Ramp clearance for the raised arm

For a ramp of rise R and run D, `tan(theta) = R / D` (30 mm over 200 mm gives 8.5 degrees). With the axle at the ramp foot, a jaw tip a distance `d_tip` ahead of the axle meets a ramp surface `d_tip tan(theta)` above the floor. When the parallelogram lifts by angle `t`:

- jaw bottom height `h = L sin t`
- tip reach shrinks by `L (1 - cos t)`
- clearance condition: `h >= (d_tip - L(1 - cos t)) tan(theta) + margin`

Solve for `t`. The calculator does this. Then design the servo range for that lift plus about 15 degrees of margin, and about 5 degrees below horizontal for floor contact tolerance.

## 6. Length budget and where the box sits

If there is a length limit, treat it as applying always, including when the arm is reaching, until the rules say otherwise. Check the carried object separately, and ask whether it counts.

Front allowance = length limit - distance from the drive axle to the rearmost point of the robot. Then:

- Jaw tip (lowered) = back stop position + pad length.
- Carried box far face = back stop position + box depth.
- Sensors under the front must stay behind the box near face, otherwise the box presses on them.

These limits pull against each other on a short robot. A short tail, an axle placed well toward the rear and a compact gripper all help.

## 7. Centre of gravity and traction

An arm ahead of the axle loads the front skid or caster, not the drive wheels, as long as its centre is not beyond the skid. If the arm's mass is beyond the skid, weight transfers off the drive wheels. Keep the battery near or behind the axle, mount the lift servo as low and as far back as the linkage allows, and check the ramp grip requirement `mu > tan(theta)` with margin.

## 8. Servo control and power

- Give the servos a 50 Hz timer separate from the motor PWM. Attach only when needed, and detach or hold position with care.
- Power the servos from a supply that can cope with stall peaks without dropping the logic rail: a dedicated 5 V buck, or the existing rail with a few hundred microfarads of bulk capacitance near the servos and ramped motion. Common ground with the controller. Verify the buck's current rating from its datasheet.
- Pulse width for SG90-class servos is roughly 500-2400 us; calibrate each end in firmware. Limit commanded angles a few degrees inside the mechanical hard stops.
- Store the calibrated open, closed, low and raised angles in non-volatile storage.

## 9. Worked example (defaults in `arm_calc.py`)

| Quantity | Value |
|---|---|
| Object | 40 mm box, 30 g |
| Open jaw gap | 60 mm (10 mm each side) |
| Travel per jaw | 12 mm, about 86 degrees of a 16 mm pitch-diameter pinion |
| Minimum normal force per pad | about 0.8 N (mu 0.2, 3 m/s^2) |
| With safety factor 4 | about 3.1 N |
| Grip servo force at stall, lowest rating, 50% efficiency | about 3.7 N, so it has little to spare without soft pads |
| Lift torque, arm flat, 50 mm links, 27 g gripper | about 0.48 kgf*cm, 40% of 1.2 kgf*cm. That is at the limit: use a stronger servo, a lighter gripper or an elastic counterbalance |
| Ramp (30 over 200 mm, 8.5 degrees) with the jaw tip 120 mm ahead of the axle | about 33 degrees of lift |
| Arm mass | about 54 g, an estimate |

## 10. More relations

**Two-servo crank-and-push-rod arm (one servo turns the upright, a second on the same axis turns a short crank).** With the push-rod parallel to the upright and the crank equal to the forearm's rear crank, the forearm angle equals the crank angle plus 180 deg. Transmission quality is `|sin(alpha - beta)|`: dead centre = 0, keep at least 0.5 over the working range. Both servos then sit on the chassis, and only the links and the gripper move.

**Gripper bolted to the forearm.** It tilts by the change in forearm angle. Give the load a stop to lean against, so the tilt makes it steadier. Check the length while carrying, not only while grabbing.

**Torque by virtual work.** For each moving mass `m_i` at height `z_i(theta)`, the torque at a joint is `d(sum m_i g z_i)/d theta`. Evaluate it numerically by turning the pose by +-0.05 deg.

**Lever length at the jaw.** Squeeze force is `F = T / r`, with `T` = 40% of the servo's rated torque and `r` = distance from the servo shaft to the pad centre. Pad travel per degree of servo error is `r x pi/180`. At 1.8 kgf.cm, r = 50 mm gives 1.4 N and 0.87 mm per degree, and r = 25 mm gives 2.8 N and 0.44 mm per degree. A light object needs little force, so the grip is usually limited by servo error and not by force.

**Grip tolerance with soft pads.** Pad squeeze is the pad travel past contact. Choose the closing angle so that the squeeze stays above zero and inside the pad thickness across the servo's error, and keep the hard jaw body clear of the object.

**Ramp clearance with the axle at the foot of the ramp.** Margin = height of the lowest point - tan(ramp angle) x its distance ahead of the axle. Check every low point, not only the jaw tip.

**Servo PWM accuracy.** Angle error = pulse error / (1900 us / 180 deg) = pulse error / 10.6 us per degree. PCA9685 oscillator +-8% -> up to 15 deg at 2000 us; ESP32 LEDC (crystal) -> 0 deg timing error, 0.12 deg resolution at 14 bit and 50 Hz.

**Pivot play.** A bolt of diameter d in a hole of diameter D gives a radial play (D-d)/2; at a crank of length L the angular play is about `(D-d)/L` rad. 3.0 in 3.4 on a 20 mm crank: 1.1 deg; with a 4.0 mm brass tube on the bolt in a 4.1 mm hole it is 0.29 deg.
