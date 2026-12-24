#!/usr/bin/env python3
"""
mass_budget.py - track the mass of a light arm and rank parts by how much
they cost the lift servo.

Why: on a lever, a gram at the tip costs far more servo torque than a gram at
the base. "Moment" (mass x distance from the lift axis) is the number to cut,
not just grams. This is how you decide WHERE to lighten.

Input: a JSON file, a list of parts. Each part needs a name and x_mm (distance
of the part's centre of mass from the lift-servo axis, measured along the
arm when it is horizontal). Give EITHER a weighed mass or a printed volume:

  [
    {"name": "grip servo SG90",  "mass_g": 9.0,  "x_mm": 95, "measured": true},
    {"name": "jaw x2",           "volume_cm3": 8.0, "fill": 0.6, "x_mm": 100},
    {"name": "link x2",          "volume_cm3": 4.5, "fill": 0.6, "x_mm": 35, "qty": 1},
    {"name": "TPU pads",         "volume_cm3": 1.2, "density": 1.21, "fill": 0.9, "x_mm": 110}
  ]

Defaults: density 1.24 g/cm3 (PLA), fill 0.6 (small part, 3 perimeters, 15%
infill) - ESTIMATES. Replace with "mass_g" + "measured": true after weighing.

Usage:
    python3 mass_budget.py parts.json --target 60 --stall-kgcm 1.2 --max-frac 0.4
    python3 mass_budget.py --demo
"""
import argparse
import json
import sys

DEMO = [
    {"name": "grip servo (SG90)", "mass_g": 9.0, "x_mm": 95, "measured": False},
    {"name": "gripper body", "volume_cm3": 9.0, "fill": 0.6, "x_mm": 85},
    {"name": "jaws x2 + racks", "volume_cm3": 8.0, "fill": 0.6, "x_mm": 100},
    {"name": "pinion", "volume_cm3": 0.8, "fill": 1.0, "x_mm": 90},
    {"name": "TPU pads x2", "volume_cm3": 1.5, "density": 1.21, "fill": 0.9, "x_mm": 110},
    {"name": "coupler", "volume_cm3": 2.0, "fill": 0.8, "x_mm": 60},
    {"name": "links x2", "volume_cm3": 4.5, "fill": 0.6, "x_mm": 30},
    {"name": "hardware (M2 screws, pins, horns)", "mass_g": 4.0, "x_mm": 60},
    {"name": "lift servo (MG90S)", "mass_g": 13.4, "x_mm": 0, "measured": False},
    {"name": "base bracket", "volume_cm3": 4.0, "fill": 0.7, "x_mm": 0},
]


def part_mass(p):
    if "mass_g" in p:
        return p["mass_g"] * p.get("qty", 1), bool(p.get("measured", False))
    dens = p.get("density", 1.24)
    fill = p.get("fill", 0.6)
    return p["volume_cm3"] * dens * fill * p.get("qty", 1), False


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="parts JSON")
    ap.add_argument("--demo", action="store_true", help="run with the built-in example")
    ap.add_argument("--target", type=float, default=60.0, help="mass target (g)")
    ap.add_argument("--stall-kgcm", type=float, default=1.2, help="design stall torque of the lift servo")
    ap.add_argument("--max-frac", type=float, default=0.4, help="max fraction of stall allowed")
    ap.add_argument("--payload-g", type=float, default=30.0, help="carried box mass (g)")
    ap.add_argument("--payload-x", type=float, default=100.0, help="box centre distance from lift axis (mm)")
    a = ap.parse_args()

    if a.demo:
        parts = DEMO
    elif a.file:
        with open(a.file) as f:
            parts = json.load(f)
    else:
        ap.print_help()
        sys.exit(1)

    rows = []
    for p in parts:
        m, meas = part_mass(p)
        x = p["x_mm"]
        rows.append((p["name"], m, x, m * x, meas))

    tot_m = sum(r[1] for r in rows)
    tot_mom = sum(r[3] for r in rows)  # g*mm
    box_mom = a.payload_g * a.payload_x
    # g*mm -> kgf*cm: (g/1000 kgf) * (mm/10 cm) = g*mm / 10000
    torque_kgcm = (tot_mom + box_mom) / 10000.0

    print(f"{'part':38s} {'mass g':>7s} {'x mm':>6s} {'moment g*mm':>12s}  share  status")
    for name, m, x, mom, meas in sorted(rows, key=lambda r: -r[3]):
        share = mom / tot_mom if tot_mom else 0
        print(f"{name[:38]:38s} {m:7.1f} {x:6.0f} {mom:12.0f}  {share:5.0%}  {'weighed' if meas else 'estimate'}")
    print("-" * 82)
    print(f"{'TOTAL':38s} {tot_m:7.1f} {'':6s} {tot_mom:12.0f}")
    print()
    print(f"Mass vs target        : {tot_m:.1f} g / {a.target:.0f} g  -> {'OK' if tot_m <= a.target else 'OVER by %.1f g' % (tot_m - a.target)}")
    frac = torque_kgcm / a.stall_kgcm
    print(f"Lift torque, arm flat : {torque_kgcm:.2f} kgf*cm (parts + {a.payload_g:.0f} g box at {a.payload_x:.0f} mm)")
    print(f"Fraction of stall     : {frac:.0%}  (limit {a.max_frac:.0%}, design stall {a.stall_kgcm} kgf*cm) -> {'OK' if frac <= a.max_frac else 'TOO HIGH'}")
    est = sum(1 for r in rows if not r[4])
    print(f"{est} of {len(rows)} lines are estimates - weigh the real parts and set \"measured\": true.")
    print("Lightening priority: the parts at the top of the moment ranking, farthest from the lift axis.")


if __name__ == "__main__":
    main()
