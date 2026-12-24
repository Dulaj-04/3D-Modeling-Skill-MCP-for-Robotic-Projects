#!/usr/bin/env python3
"""
arm_calc.py - first-pass numbers for a light 2-servo pick arm
(parallelogram lift + parallel-jaw gripper) on a small mobile robot.

Run it BEFORE modelling so the CAD dimensions come from numbers, not guesses.
All lengths mm, masses g, torques kgf*cm unless stated. Every default can be
overridden on the command line, e.g.:

    python3 arm_calc.py --link 75 --tip-ahead 125 --servo-stall 1.2

Defaults describe an example: a 40 mm box of 30 g, and a 9 g / 13.4 g
micro-servo pair. Servo stall torque defaults to 1.2 kgf*cm on purpose:
SG90 clones are listed anywhere between 1.2 and 1.8 kgf*cm, so design to the
low number and treat anything better as margin.
"""
import argparse
import math

G = 9.81  # m/s^2


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    # --- object -----------------------------------------------------------
    p.add_argument("--box-w", type=float, default=40.0, help="box width between jaw faces (mm)")
    p.add_argument("--box-mass", type=float, default=30.0, help="heaviest box (g)")
    p.add_argument("--side-margin", type=float, default=10.0, help="lateral clearance per side when open (mm)")
    p.add_argument("--mu", type=float, default=0.2, help="pad/box friction (bare PLA ~0.2; Parker quotes 0.2-0.4)")
    p.add_argument("--safety", type=float, default=4.0, help="friction-grip safety factor (Parker suggests 4)")
    p.add_argument("--accel", type=float, default=3.0, help="peak robot accel/decel seen by the box (m/s^2)")
    # --- gripper ----------------------------------------------------------
    p.add_argument("--pinion-r", type=float, default=8.0, help="rack-and-pinion pitch radius (mm)")
    p.add_argument("--overtravel", type=float, default=2.0, help="extra jaw travel per side beyond box contact (mm)")
    p.add_argument("--gear-eff", type=float, default=0.5, help="printed rack-and-pinion efficiency incl. slider friction")
    # --- servos -----------------------------------------------------------
    p.add_argument("--servo-stall", type=float, default=1.2, help="lift/grip servo stall torque (kgf*cm), design value")
    p.add_argument("--max-load-frac", type=float, default=0.4, help="max fraction of stall you allow continuously")
    # --- lift -------------------------------------------------------------
    p.add_argument("--link", type=float, default=50.0, help="parallelogram link length, pivot to pivot (mm)")
    p.add_argument("--link-mass", type=float, default=4.0, help="mass of ONE link (g)")
    p.add_argument("--grip-mass", type=float, default=27.0, help="whole gripper assembly incl. servo (g)")
    p.add_argument("--lift-servo-mass", type=float, default=13.4, help="lift servo (g), MG90S")
    p.add_argument("--bracket-mass", type=float, default=6.0, help="base bracket + fasteners for the lift servo (g)")
    p.add_argument("--grip-com", type=float, default=30.0, help="gripper CoM ahead of the coupler pivot (mm)")
    # --- ramp / envelope --------------------------------------------------
    p.add_argument("--ramp-rise", type=float, default=30.0, help="height of a ramp to clear (mm), 0 for none")
    p.add_argument("--ramp-run", type=float, default=200.0, help="length of that ramp along the floor (mm)")
    p.add_argument("--backstop", type=float, default=90.0, help="gripper back stop (box near face) ahead of axle when LOWERED (mm)")
    p.add_argument("--pad-len", type=float, default=30.0, help="jaw pad length along the box side (mm)")
    p.add_argument("--box-d", type=float, default=40.0, help="box depth along travel direction (mm)")
    p.add_argument("--array-front", type=float, default=70.0, help="front edge of any floor sensor ahead of axle (mm)")
    p.add_argument("--tip-ahead", type=float, default=None, help="override jaw tip ahead of axle when lowered (default backstop + pad-len)")
    p.add_argument("--ramp-margin", type=float, default=10.0, help="clearance wanted above ramp surface (mm)")
    p.add_argument("--robot-len", type=float, default=300.0, help="max robot length (mm)")
    p.add_argument("--axle-to-rear", type=float, default=120.0, help="rear-most point behind drive axle (mm)")
    # --- CG ---------------------------------------------------------------
    p.add_argument("--robot-mass", type=float, default=500.0, help="robot mass WITHOUT arm (g)")
    p.add_argument("--robot-cg", type=float, default=0.0, help="CG position relative to axle, + = forward (mm)")
    p.add_argument("--support-ahead", type=float, default=90.0, help="front skid/caster distance ahead of axle (mm)")
    p.add_argument("--arm-com-ahead", type=float, default=90.0, help="arm assembly CoM ahead of axle (mm)")
    a = p.parse_args()
    if a.tip_ahead is None:
        a.tip_ahead = a.backstop + a.pad_len

    print("=" * 66)
    print(" GRIPPER (parallel jaw, one servo, two racks on one pinion)")
    print("=" * 66)
    opening = a.box_w + 2 * a.side_margin
    stroke_jaw = (opening - a.box_w) / 2 + a.overtravel
    phi = stroke_jaw / a.pinion_r  # rad
    print(f" Jaw gap when open           : {opening:.1f} mm  (box {a.box_w:.0f} + 2 x {a.side_margin:.0f})")
    print(f" Travel per jaw to grip      : {stroke_jaw:.1f} mm  (incl. {a.overtravel:.1f} mm over-travel)")
    print(f" Pinion rotation needed      : {math.degrees(phi):.0f} deg  (servo has ~180 deg; want <= ~120)")
    if math.degrees(phi) > 120:
        print("   !! too much rotation - shrink pinion radius or side margin")

    w = a.box_mass * 1e-3 * G
    f_dyn = math.hypot(w, a.box_mass * 1e-3 * a.accel)
    n_min = f_dyn / (2 * a.mu)
    n_design = n_min * a.safety
    t_servo = a.servo_stall * 9.80665 / 100  # N*m
    f_avail = a.gear_eff * t_servo / (2 * a.pinion_r * 1e-3)  # each rack carries F, torque = 2*F*r
    print(f" Load to hold (weight+accel) : {f_dyn:.3f} N")
    print(f" Min normal force per pad    : {n_min:.2f} N (mu={a.mu})")
    print(f" Design normal force (x{a.safety:.0f})   : {n_design:.2f} N")
    print(f" Force servo can deliver     : {f_avail:.1f} N at stall (eff {a.gear_eff:.0%})")
    print(f"   = {f_avail / n_min:.0f}x the bare minimum, {f_avail / n_design:.1f}x the safety-factored design force")
    if f_avail >= 2 * n_design:
        print(" => grip force is comfortable. The real risks are alignment tolerance, mass and stalling the servo.")
    else:
        print(" => little force to spare: use soft pads (higher mu), a smaller pinion or a stronger servo.")
    print("    Command a fixed closed angle just under box width (soft pads), never stall the servo.")

    print()
    print("=" * 66)
    print(" LIFT (parallelogram: gripper stays level, one servo)")
    print("=" * 66)
    m_coupler = a.grip_mass + a.box_mass
    # conservative: full gravity moment about servo axis at horizontal arm
    t_cp = m_coupler * 1e-3 * G * (a.link + a.grip_com) * 1e-3
    t_links = 2 * a.link_mass * 1e-3 * G * (a.link / 2) * 1e-3
    t_tot_kgcm = (t_cp + t_links) / 9.80665 * 100
    frac = t_tot_kgcm / a.servo_stall
    print(f" Payload at coupler          : {m_coupler:.0f} g (gripper {a.grip_mass:.0f} + box {a.box_mass:.0f})")
    print(f" Worst-case torque (arm flat): {t_tot_kgcm:.2f} kgf*cm")
    print(f" Fraction of design stall    : {frac:.0%}  (limit {a.max_load_frac:.0%})  -> {'OK' if frac <= a.max_load_frac else 'TOO HIGH: shorten link, lighten gripper, add a rubber-band counterbalance, or use a stronger servo'}")

    print()
    print("=" * 66)
    print(" RAMP CLEARANCE (jaws raised for the climb)")
    print("=" * 66)
    th_r = math.atan2(a.ramp_rise, a.ramp_run)
    print(f" Ramp angle                  : {math.degrees(th_r):.1f} deg  (tan = {math.tan(th_r):.3f})")
    # Solve lift angle: jaw-bottom height h = link*sin(t); tip reach shrinks by link*(1-cos t)
    best = None
    for i in range(0, 801):
        t = math.radians(i / 10)
        h = a.link * math.sin(t)
        tip = a.tip_ahead - a.link * (1 - math.cos(t))
        need = tip * math.tan(th_r) + a.ramp_margin
        if h >= need:
            best = (i / 10, h, tip, need)
            break
    if best:
        t, h, tip, need = best
        print(f" Lowered tip ahead of axle   : {a.tip_ahead:.0f} mm")
        print(f" Lift angle needed           : {t:.1f} deg -> jaw bottom {h:.0f} mm above floor")
        print(f" (tip then {tip:.0f} mm ahead of axle, ramp surface there {tip * math.tan(th_r):.0f} mm + {a.ramp_margin:.0f} mm margin = {need:.0f} mm)")
        print(f" Design the lift servo range for >= {t + 15:.0f} deg of travel (margin) plus ~5 deg below horizontal for floor contact tolerance")
    else:
        print(" !! link too short to clear the ramp - lengthen link or pull the gripper back")

    print()
    print("=" * 66)
    print(f" LENGTH BUDGET ({a.robot_len:.0f} mm limit assumed to apply at ALL times)")
    print("=" * 66)
    front = a.robot_len - a.axle_to_rear
    box_far = a.backstop + a.box_d
    print(f" Front allowance ahead of axle     : {front:.0f} mm  (= {a.robot_len:.0f} - {a.axle_to_rear:.0f} behind axle)")
    print(f" Jaw tip (lowered)                 : {a.tip_ahead:.0f} mm -> spare {front - a.tip_ahead:.0f} mm")
    print(f" Carried box far face              : {box_far:.0f} mm -> spare {front - box_far:.0f} mm (strict reading: box counts as robot)")
    print(f" Gap between floor sensor and box  : {a.backstop - a.array_front:.0f} mm (array front {a.array_front:.0f}, box near face {a.backstop:.0f})")
    if a.tip_ahead > front:
        print("   !! jaws break the length limit - move the axle forward / shorten the tail / shorten the pads")
    if box_far > front:
        print(f"   !! carried box would stick out past {a.robot_len:.0f} mm: ask whether a carried object counts toward the limit")
    if a.backstop - a.array_front < 5:
        print("   !! box would be pressed onto the floor sensor: move the back stop forward or the array back")

    print()
    print("=" * 66)
    print(" CENTRE OF GRAVITY / TRACTION")
    print("=" * 66)
    arm_mass = a.grip_mass + 2 * a.link_mass + a.lift_servo_mass + a.bracket_mass
    m_tot = a.robot_mass + arm_mass
    cg = (a.robot_mass * a.robot_cg + arm_mass * a.arm_com_ahead) / m_tot
    # simple 2-support model: axle (drive wheels) and front skid at +support_ahead
    n_skid = m_tot * G * 1e-3 * cg / a.support_ahead
    n_axle = m_tot * G * 1e-3 - n_skid
    n_axle0 = a.robot_mass * G * 1e-3 * (1 - a.robot_cg / a.support_ahead)
    print(f" Arm assembly mass (est.)    : {arm_mass:.0f} g")
    print(f" CG moves from {a.robot_cg:.0f} mm to {cg:.0f} mm ahead of the axle")
    print(f" Drive-wheel load            : {n_axle0:.2f} N -> {n_axle:.2f} N ({(n_axle / n_axle0 - 1):+.0%})")
    if cg > 0.4 * a.support_ahead:
        print("   !! CG is far forward: drive wheels lose grip on the ramp - move battery rearward")
    print(" (Robot with arm raised on the ramp: CG shifts rearward anyway; check grip mu > tan(ramp) with margin.)")


if __name__ == "__main__":
    main()
