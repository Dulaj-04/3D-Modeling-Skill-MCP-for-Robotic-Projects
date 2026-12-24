"""Example of the two sketches: very simple line art, then a dimensioned sheet drawn to scale.
usage: python3 draw_example.py OUTPUT_DIR"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

OUT = sys.argv[1]
INK, DIM, PART, BOUGHT = "#1d2733", "#b3261e", "#dbe6f3", "#f3e3c3"

# sizes in mm; every one appears on the detailed sketch
W, H, T, FOOT = 54, 42, 3, 20            # plate width, height, thickness; foot depth behind plate
ZC, EYE_D, EYE_SP = 28, 16.5, 26         # sensor centre height, eye hole, eye spacing
M2_D, M2_X, M2_Z = 2.4, 41.5, 16.8       # board screws
M3_D, M3_X, M3_Y = 3.4, 40, 10           # foot screws, distance behind the plate
BOARD_W, BOARD_H, BOARD_T = 45, 20, 1.6
CHASSIS_T = 5


def concept():
    """Plain line art: outline only, no colour, no sizes."""
    fig, ax = plt.subplots(figsize=(9, 5))
    line = dict(color="black", lw=2.2, solid_capstyle="round", solid_joinstyle="round")
    ax.plot([-60, 18, 18, -60], [0, 0, -8, -8], **line)                        # robot
    ax.plot([-14, 14, 14, 10, 10, -14, -14], [0, 0, 42, 42, 4, 4, 0], **line)  # foot and plate
    ax.plot([-12, 10], [4, 26], **line)                                        # rib
    ax.plot([14, 23, 23, 14], [20, 20, 36, 36], **line)                        # sensor
    ax.plot([-6, -6], [10, -13], **line)                                       # screw
    ax.plot([-9, -3], [10, 10], **line)
    ax.annotate("", (48, 28), (27, 28), arrowprops=dict(arrowstyle="->", lw=1.6))
    for text, x, y in (("sensor", 20, 40), ("plate", -4, 38), ("rib", -8, 17), ("screw", -4, -14), ("robot", -50, -5.5)):
        ax.text(x, y, text, fontsize=13)
    ax.set_title("1. Is this what you mean?", fontsize=15, loc="left")
    ax.set_xlim(-64, 52); ax.set_ylim(-18, 48); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(OUT + "/1-line-art.png", dpi=130, bbox_inches="tight", facecolor="white"); plt.close(fig)


def dim(ax, a, b, off, label, vertical=False):
    """Dimension between a and b on one axis, drawn at `off` on the other."""
    p, q = ((off, a), (off, b)) if vertical else ((a, off), (b, off))
    ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color=DIM, lw=1.2, shrinkA=0, shrinkB=0))
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ax.text(*mid, label, color=DIM, fontsize=10, ha="center", va="center", rotation=90 if vertical else 0,
            bbox=dict(fc="white", ec="none", pad=1.2))


def ext(ax, *lines):
    for x, y in lines:
        ax.plot(x, y, color=DIM, lw=0.6)


def tag(ax, n, xy, at):
    ax.annotate(str(n), xy, at, color="white", fontsize=10, ha="center", va="center", weight="bold",
                bbox=dict(boxstyle="circle,pad=0.25", fc=INK, ec=INK), arrowprops=dict(arrowstyle="-", color=INK, lw=1))


def detail():
    fig = plt.figure(figsize=(15, 11.5))
    grid = fig.add_gridspec(2, 2, width_ratios=[1.25, 1], height_ratios=[1.3, 1], hspace=0.08, wspace=0.05)
    front, side, top, notes = (fig.add_subplot(grid[i, j]) for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)))

    ax = front
    ax.set_title("Front", loc="left", color=INK, fontsize=13)
    ax.add_patch(Rectangle((-W / 2, 0), W, H, fc=PART, ec=INK, lw=2))
    ax.add_patch(Rectangle((-BOARD_W / 2, ZC - BOARD_H / 2), BOARD_W, BOARD_H, fc="none", ec="#8a6d2f", lw=1.2, ls="--"))
    for s in (-1, 1):
        ax.add_patch(Circle((s * EYE_SP / 2, ZC), EYE_D / 2, fc="white", ec=INK, lw=1.6))
        for z in (-1, 1):
            ax.add_patch(Circle((s * M2_X / 2, ZC + z * M2_Z / 2), M2_D / 2, fc="white", ec=INK, lw=1.4))
    ax.plot([-W / 2, W / 2], [T, T], color=INK, lw=1, ls="--")
    dim(ax, -W / 2, W / 2, -13, f"{W}"); dim(ax, -M2_X / 2, M2_X / 2, H + 6, f"{M2_X}"); dim(ax, -EYE_SP / 2, EYE_SP / 2, -6, f"{EYE_SP}")
    dim(ax, 0, H, -W / 2 - 14, f"{H}", True); dim(ax, 0, ZC, -W / 2 - 7, f"{ZC}", True)
    dim(ax, ZC - M2_Z / 2, ZC + M2_Z / 2, W / 2 + 6, f"{M2_Z}", True)
    top_z = ZC + M2_Z / 2
    ext(ax, ([-M2_X / 2] * 2, [top_z, H + 7]), ([M2_X / 2] * 2, [top_z, H + 7]), ([-EYE_SP / 2] * 2, [ZC, -7]), ([EYE_SP / 2] * 2, [ZC, -7]),
        ([-W / 2] * 2, [0, -14]), ([W / 2] * 2, [0, -14]), ([-W / 2 - 15, -W / 2], [0, 0]), ([-W / 2 - 15, -W / 2], [H, H]),
        ([-W / 2 - 8, 0], [ZC, ZC]), ([M2_X / 2, W / 2 + 7], [top_z, top_z]), ([M2_X / 2, W / 2 + 7], [ZC - M2_Z / 2] * 2))
    tag(ax, 1, (EYE_SP / 2 + 4, ZC - 7), (W / 2 + 13, 12)); tag(ax, 2, (M2_X / 2 + 0.8, top_z + 0.8), (W / 2 + 13, H + 4))
    ax.set_xlim(-46, 44); ax.set_ylim(-17, 52)

    ax = side
    ax.set_title("Side", loc="left", color=INK, fontsize=13)
    ax.add_patch(Rectangle((-34, -CHASSIS_T), 37, CHASSIS_T, fc="#d5d9df", ec=INK, lw=1.2))
    ax.text(-33, -CHASSIS_T - 4, "chassis", fontsize=10, color=INK)
    ax.add_patch(Polygon([(0, 0), (T, 0), (T, H), (0, H), (0, T), (-FOOT, T), (-FOOT, 0)], fc=PART, ec=INK, lw=2))
    ax.plot([-FOOT, 0], [T, 22], color=INK, lw=1.4, ls="--")
    ax.add_patch(Rectangle((-1 - BOARD_T, ZC - BOARD_H / 2), BOARD_T, BOARD_H, fc=BOUGHT, ec=INK, lw=1.2))
    ax.add_patch(Rectangle((-1, ZC - 8), 12, 16, fc="none", ec="#8a6d2f", lw=1.2, ls="--"))
    ax.plot([-M3_Y, -M3_Y], [T + 3, -CHASSIS_T - 5], color=INK, lw=3)
    dim(ax, 0, T, H + 5, f"{T}"); dim(ax, -FOOT, 0, -16, f"{FOOT}"); dim(ax, -M3_Y, 0, -11, f"{M3_Y}")
    dim(ax, T, ZC - BOARD_H / 2, -8, f"{ZC - BOARD_H // 2 - T} gap", True); dim(ax, 0, T, -27, f"{T}", True); dim(ax, T, 22, -24, "19 rib", True)
    ext(ax, ([-FOOT] * 2, [0, -17]), ([0, 0], [0, -17]), ([0, 0], [H, H + 6]), ([T, T], [H, H + 6]), ([-28, -FOOT], [0, 0]), ([-28, -FOOT], [T, T]),
        ([-25, 0], [22, 22]), ([-9, -1], [ZC - BOARD_H / 2] * 2))
    tag(ax, 3, (-M3_Y, -7), (-20, -9)); tag(ax, 4, (-8.4, 13.5), (-16, 32))
    ax.set_xlim(-38, 20); ax.set_ylim(-20, 52)

    ax = top
    ax.set_title("Top (sensor hidden)", loc="left", color=INK, fontsize=13)
    ax.add_patch(Rectangle((-W / 2, -FOOT), W, FOOT, fc=PART, ec=INK, lw=2))
    ax.add_patch(Rectangle((-W / 2, 0), W, T, fc="#b9cde6", ec=INK, lw=2))
    for s in (-1, 1):
        ax.add_patch(Rectangle((-W / 2 if s < 0 else W / 2 - T, -FOOT), T, FOOT, fc="#b9cde6", ec=INK, lw=1.4))
        ax.add_patch(Circle((s * M3_X / 2, -M3_Y), M3_D / 2, fc="white", ec=INK, lw=1.4))
    dim(ax, -M3_X / 2, M3_X / 2, -M3_Y - 4, f"{M3_X}"); dim(ax, W / 2 - T, W / 2, -FOOT - 5, f"{T}")
    dim(ax, -W / 2, -M3_X / 2, 8, f"{(W - M3_X) // 2}")
    ext(ax, ([-M3_X / 2] * 2, [-M3_Y, 9]), ([-W / 2] * 2, [T, 9]), ([W / 2 - T] * 2, [-FOOT, -FOOT - 6]), ([W / 2] * 2, [-FOOT, -FOOT - 6]))
    tag(ax, 5, (M3_X / 2 + 1, -M3_Y + 1), (W / 2 + 10, -4))
    ax.set_xlim(-46, 44); ax.set_ylim(-29, 13)

    for ax in (front, side, top):
        ax.set_aspect("equal"); ax.axis("off")
    notes.axis("off")
    stack = T + CHASSIS_T + 2.4
    notes.text(0, 0.98, "\n".join((
        f"1  Sensor eyes: 2 holes, {EYE_D} mm wide  (16 mm eye + 0.25 per side)",
        f"2  Board screws: 4 x M2, {M2_D} mm holes",
        f"3  Foot screws: 2 x M3 x 12 with nuts",
        f"     {T} foot + {CHASSIS_T} chassis + 2.4 nut = {stack:.1f}, so 12 long",
        f"4  Gap under the board: {ZC - BOARD_H // 2 - T} mm for the plug and wires",
        f"5  Foot holes: {M3_D} mm, so M3 passes freely",
        "",
        "Walls 3 mm. PLA or PETG, printed lying on its front face.",
        "",
        "MEASURE BEFORE BUILDING: eye width and spacing,",
        "board size, board holes, chassis thickness.")), va="top", fontsize=12, color=INK, linespacing=1.55)
    fig.suptitle("2. Detailed sketch: distance sensor mount, all sizes in mm   (example only, not approved)", x=0.13, y=0.93, ha="left", fontsize=16, color=INK)
    fig.savefig(OUT + "/2-detailed-sketch.png", dpi=120, bbox_inches="tight", facecolor="white"); plt.close(fig)


concept(); detail()
