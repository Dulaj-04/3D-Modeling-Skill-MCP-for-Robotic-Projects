# Side Notes - Servo Power and Equipment

Background facts for when the user asks. The skill is about 3D modelling and mechanical design, so do not let these notes drive or delay a design.

## Power facts gathered for SG90-class servos

| Item | Value seen | Source type |
|---|---|---|
| Operating voltage | 4.8-6 V (5 V typical) | Datasheets and vendor pages |
| Idle current | about 10 mA | Forum measurement |
| Moving current | about 100-300 mA | Forum measurement and vendor blog |
| Stall current | 360 mA measured in one test; about 550 mA in one doc; 700 mA or more quoted elsewhere | Sources disagree: **measure your own servos** |
| Peak power seen in one test | 2-2.5 W spikes on long moves, 0.5 W normal | Hobby project log |
| Signal | 50 Hz, about 0.5-2.4 ms pulse for the full range (SG90 datasheet: 500-2400 us) | Datasheet |

Consistent advice across sources:
- Do not power servos from a microcontroller board's regulator: stall/inrush pulls the rail down and causes resets.
- Use a separate supply for the servos and join the grounds.
- Add bulk capacitance near the servos (sources quote 100 uF to 1000 uF).
- Ramp motion; do not stall.
- Keep signal wires short.

Design implication for the mechanics (not the electronics): elastic closing and position commands that stop short of a stall reduce the current the supply must handle.

## Equipment and consumables

| Item | Why |
|---|---|
| Digital calipers | Measure servos, holes, pads; radius vs diameter |
| Kitchen/jewellery scale (0.1 g) | Weigh printed parts and servos for the mass table |
| M2 screws (6, 8, 10, 12 mm), M2 nuts, washers; nylon M2 optional | Servo ears, horn, gripper hardware |
| M3 screws and nuts | Pivots, chassis mounting |
| Brass tube 4 x 3 mm, 3 mm bolts or 623ZZ bearings | Pivot bushings/bearings |
| Small rubber bands or a thin elastic cord | Counterbalance, elastic gripper close |
| TPU filament or 1-2 mm rubber/EVA foam sheet | Grip pads |
| Thread-locker (low strength) or nylon-insert nuts | Screws that vibrate loose |
| Servo tester or a firmware calibration menu | Centre servos before assembly, set limits |
| Needle files, deburring knife | Deburr sliders and pivots |
| Dummy object with the real size and weight | Function tests (make several with different weights) |
| Mock-up of the ramp or step | Clearance tests |
| Test coupon prints | Tolerance data |
| Spare SG90/MG90S servos (same batch) | Measure variation; keep a spare |
| Camera | Photograph tests for the design log |

