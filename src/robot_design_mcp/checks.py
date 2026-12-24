"""Checks on a size sheet, before anything is drawn in 3D.

Every check answers pass, fail, warn or not checked. "Not checked" is never a
pass: it means the sheet does not hold what the check needs.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# ISO 273 clearance holes: fine, medium, coarse.
CLEARANCE = {"M2": (2.2, 2.4, 2.6), "M2.5": (2.7, 2.9, 3.1), "M3": (3.2, 3.4, 3.6), "M4": (4.3, 4.5, 4.8),
             "M5": (5.3, 5.5, 5.8)}
PITCH = {"M2": 0.4, "M2.5": 0.45, "M3": 0.5, "M4": 0.7, "M5": 0.8}
# Largest nut height: plain ISO 4032, and DIN 985 with the nylon ring.
NUT = {"M2": 1.6, "M2.5": 2.0, "M3": 2.4, "M4": 3.2, "M5": 4.7}
LOCKNUT = {"M2": 2.8, "M2.5": 3.8, "M3": 4.0, "M4": 5.0, "M5": 5.0}
# Usual ranges for printed parts. M3 comes from the study, M2 from the skill's guide.
SELF_TAP = {"M2": (1.6, 1.8), "M3": (2.5, 2.9)}
INSERT = {"M3": (3.9, 4.3)}
LENGTHS = (3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 25, 30, 35, 40, 45, 50)
# Clearance per side in mm.
FITS = {"press": (0.0, 0.1), "locating": (0.1, 0.2), "removable": (0.2, 0.3), "moving": (0.3, 0.5)}

Source = Literal["you_said", "measured", "datasheet_confirmed", "datasheet", "suggested", "needs_measuring", "unknown"]
KNOWN = ("you_said", "measured", "datasheet_confirmed")


class _Row(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Size(_Row):
    name: str
    mm: float | None = Field(None, description="Leave empty while it is not known")
    source: Source = "unknown"
    bought_part: bool = Field(False, description="True for a size of anything not made by us: servo, board, bearing")


class Hole(_Row):
    name: str
    diameter_mm: float = Field(gt=0, description="Diameter, not radius")
    use: Literal["clearance", "self_tapping", "heat_insert", "other"] = "clearance"
    screw: str = Field("", description="M2, M2.5, M3, M4 or M5")
    plastic_around_mm: float | None = Field(None, description="Thinnest plastic between the hole and any edge")


class Wall(_Row):
    name: str
    mm: float = Field(gt=0)
    carries_load: bool = False


class Gap(_Row):
    name: str
    per_side_mm: float = Field(description="Clearance on each side, not in total")
    fit: Literal["press", "locating", "removable", "moving"]


class Screw(_Row):
    name: str
    screw: str = Field(description="M2, M2.5, M3, M4 or M5")
    length_mm: float = Field(gt=0, description="Length under the head")
    clamped_mm: float = Field(ge=0, description="Total thickness between the head and the nut or thread")
    into: Literal["nut", "locknut", "plastic", "insert"] = "nut"
    room_beyond_mm: float | None = Field(None, description="Depth available past the clamped parts, nut included")


class Joint(_Row):
    name: str
    supported_both_sides: bool | None = None
    has_end_stop: bool | None = None


class Sheet(_Row):
    """The agreed sizes of one part. Leave out what does not apply."""

    part: str = "part"
    outer_mm: tuple[float, float, float] | None = Field(None, description="Width, depth, height of the part")
    limit_mm: tuple[float, float, float] | None = Field(None, description="Space it must fit in, same order")
    bed_mm: tuple[float, float, float] | None = Field(None, description="Printer size, same order")
    nozzle_mm: float = 0.4
    sizes: list[Size] = []
    holes: list[Hole] = []
    walls: list[Wall] = []
    gaps: list[Gap] = []
    screws: list[Screw] = []
    joints: list[Joint] = []


def _norm(screw: str) -> str:
    s = screw.upper().replace(" ", "").split("X")[0]
    return s


def check(sheet: Sheet) -> dict:
    out: list[dict] = []

    def add(result, what, why):
        out.append(dict(result=result, check=what, why=why))

    for s in sheet.sizes:
        what = f"size '{s.name}'"
        if s.mm is None or s.source == "needs_measuring":
            add("fail", what, "Not measured yet. Do not build a pocket or hole pattern from it.")
        elif s.mm <= 0:
            add("fail", what, f"{s.mm:g} mm is not a real size.")
        elif s.bought_part and s.source not in ("measured", "datasheet_confirmed", "you_said"):
            add("fail", what, f"This belongs to a bought part, and its source is '{s.source}'. Confirm it with a "
                              "datasheet and the user, or measure it.")
        elif s.source not in KNOWN:
            add("warn", what, f"{s.mm:g} mm is '{s.source}'. Point it out on the sketch so the user can object.")
        else:
            add("pass", what, f"{s.mm:g} mm, {s.source.replace('_', ' ')}.")

    for h in sheet.holes:
        what, sc = f"hole '{h.name}'", _norm(h.screw)
        d = h.diameter_mm
        if h.use == "clearance" and sc in CLEARANCE:
            fine, medium, coarse = CLEARANCE[sc]
            if d < fine:
                add("fail", what, f"{d:g} mm is too tight for a free {sc} screw. Use {medium:g} mm.")
            elif d < medium:
                add("warn", what, f"{d:g} mm is the fine ISO 273 fit for {sc}. Printed holes come out small, so use "
                                  f"{medium:g} mm unless this printer is known to be accurate.")
            elif d <= coarse:
                add("pass", what, f"{d:g} mm lets {sc} pass freely.")
            else:
                add("warn", what, f"{d:g} mm is looser than the coarse fit for {sc} ({coarse:g} mm).")
        elif h.use in ("self_tapping", "heat_insert") and sc in (r := SELF_TAP if h.use == "self_tapping" else INSERT):
            lo, hi = r[sc]
            tip = " The insert's own datasheet decides." if h.use == "heat_insert" else " Try it on a small test piece."
            add("pass" if lo <= d <= hi else "warn", what,
                f"{d:g} mm {'is in' if lo <= d <= hi else 'is outside'} the usual {lo:g}-{hi:g} mm for {sc}.{tip}")
        else:
            add("not checked", what, "No rule for this use and screw size.")
        if h.plastic_around_mm is None:
            add("not checked", f"plastic around '{h.name}'", "The sheet does not say how much is left to the edge.")
        else:
            need = 1.6 if h.use == "heat_insert" else 1.2
            ok = h.plastic_around_mm >= need
            add("pass" if ok else "fail", f"plastic around '{h.name}'",
                f"{h.plastic_around_mm:g} mm, needs at least {need:g} mm.")

    for w in sheet.walls:
        lines = w.mm / sheet.nozzle_mm
        need = 6 if w.carries_load else 2
        why = f"{w.mm:g} mm is {lines:.1f} lines of a {sheet.nozzle_mm:g} mm nozzle"
        if lines < need - 1e-6:
            add("fail", f"wall '{w.name}'", f"{why}. A wall like this needs at least {need} "
                                            f"({need * sheet.nozzle_mm:g} mm).")
        else:
            add("pass", f"wall '{w.name}'", why + ".")

    for g in sheet.gaps:
        lo, hi = FITS[g.fit]
        why = f"{g.per_side_mm:g} mm per side. A {g.fit} fit usually has {lo:g}-{hi:g} mm."
        if g.per_side_mm < lo - 1e-9:
            add("fail", f"gap '{g.name}'", why + " It will bind.")
        elif g.per_side_mm > hi + 1e-9:
            add("warn", f"gap '{g.name}'", why + " It will be loose.")
        else:
            add("pass", f"gap '{g.name}'", why + " Confirm with a small test print.")

    for s in sheet.screws:
        what, sc = f"screw '{s.name}'", _norm(s.screw)
        if sc not in PITCH:
            add("not checked", what, f"No data for '{s.screw}'. Known: {', '.join(PITCH)}.")
            continue
        nut = {"nut": NUT, "locknut": LOCKNUT}.get(s.into)
        grip = nut[sc] + 2 * PITCH[sc] if nut else 2 * float(sc[1:])
        need = s.clamped_mm + grip
        reason = (f"{s.clamped_mm:g} clamped + {nut[sc]:g} {s.into} + {2 * PITCH[sc]:g} thread showing" if nut else
                  f"{s.clamped_mm:g} clamped + {grip:g} of thread in the {s.into}")
        if s.length_mm < need - 1e-9:
            better = next((x for x in LENGTHS if x >= need), None)
            add("fail", what, f"{sc} x {s.length_mm:g} is too short: {reason} = {need:g} mm."
                              + (f" Use {sc} x {better}." if better else ""))
        elif s.room_beyond_mm is None:
            add("not checked", what, f"Long enough ({reason} = {need:g} mm), but the sheet does not say how much room "
                                     "there is behind it.")
        elif s.length_mm > s.clamped_mm + s.room_beyond_mm + 1e-9:
            add("fail", what, f"{sc} x {s.length_mm:g} hits the bottom: only {s.clamped_mm + s.room_beyond_mm:g} mm "
                              "of room.")
        else:
            add("pass", what, f"{sc} x {s.length_mm:g}: {reason} = {need:g} mm, and it does not hit the bottom.")

    for j in sheet.joints:
        for ok, what, bad in ((j.supported_both_sides, "held on both sides",
                               "Add a bearing, bushing or pin opposite the motor, so its shaft only turns."),
                              (j.has_end_stop, "end stop", "Add a hard stop, away from the axis and replaceable.")):
            label = f"joint '{j.name}': {what}"
            add("not checked", label, "Not stated.") if ok is None else add("pass" if ok else "warn", label,
                                                                            "Yes." if ok else bad)

    if sheet.outer_mm:
        for box, what in ((sheet.limit_mm, "space limit"), (sheet.bed_mm, "printer bed")):
            if box is None:
                add("not checked", what, "Not given.")
                continue
            a, b = sheet.outer_mm, box
            fits = all(x <= y + 1e-9 for x, y in zip(a, b))
            turned = a[1] <= b[0] and a[0] <= b[1] and a[2] <= b[2]
            size = " x ".join(f"{x:g}" for x in a) + " in " + " x ".join(f"{x:g}" for x in b)
            if fits:
                add("pass", what, size + ".")
            elif what == "printer bed" and turned:
                add("pass", what, size + ", turned by 90 degrees.")
            elif what == "printer bed" and all(x <= y for x, y in zip(sorted(a), sorted(b))):
                add("warn", what, size + ". It only fits on another side, so check the print direction.")
            else:
                add("fail", what, size + ". " + ("Choose where it splits." if what == "printer bed" else "Too big."))
    elif sheet.limit_mm or sheet.bed_mm:
        add("not checked", "outer size", "The sheet has no outer size.")

    count = {k: sum(o["result"] == k for o in out) for k in ("fail", "warn", "not checked", "pass")}
    order = {k: i for i, k in enumerate(count)}
    out.sort(key=lambda o: order[o["result"]])
    if not out:
        verdict = "Empty sheet: nothing was checked."
    elif count["fail"]:
        verdict = f"Not ready to draw in 3D: {count['fail']} to fix."
    elif count["not checked"]:
        verdict = f"No failures, but {count['not checked']} could not be checked. Do not call it finished."
    else:
        verdict = "All checks that apply passed. The user still has to approve the sketch."
    return dict(part=sheet.part, verdict=verdict, count=count, checks=out,
                covers="Only the numbers in this sheet. Strength, collisions and assembly order are not checked here.")
