"""The study data: search designs, look up common sizes, find rules, mistakes, reasons and lessons from tutorials."""

from __future__ import annotations

import json
import math
import re
import statistics
from functools import lru_cache
from importlib.resources import files

# How much a match in each field is worth.
WEIGHTS = {
    "name": 6, "family": 4, "category": 4, "technique": 3, "joints": 3, "drive": 3, "structure": 3,
    "clever": 3, "lesson": 3, "assembly": 2, "seen_inside": 2, "how_modelled": 2, "competition": 2, "result": 1,
    "site": 1, "team_says": 2, "why_it_may_have_done_well_our_reading": 1,
}
STOP = set("a an and any are as at be by can do for from has have how i in into is it its me my of on or our "
           "mm cm robot robots robotic show that the their them this to use used using want what which with design "
           "designs model part parts".split())
SAME = {
    "tendon": ["cord", "string", "rope"], "cord": ["tendon", "string"], "cable": ["cord", "wire", "tendon"],
    "claw": ["gripper", "jaw"], "gripper": ["claw", "jaw"], "jaw": ["gripper", "claw"],
    "leg": ["quadruped", "hexapod", "biped"], "walking": ["quadruped", "hexapod", "biped"],
    "dog": ["quadruped"], "spider": ["hexapod"], "car": ["rc", "wro", "wheeled"],
    "track": ["tracked", "tank"], "tank": ["tracked", "track"], "chassis": ["frame", "base"],
    "prosthetic": ["prosthesis", "hand"], "exoskeleton": ["exo"], "backlash": ["play"],
    "harmonic": ["strain", "wave"], "gearbox": ["actuator", "planetary", "cycloidal", "gear"],
    "enclosure": ["shell", "housing", "case", "box"], "bracket": ["mount", "holder"], "mount": ["bracket", "holder"],
    "ultrasonic": ["sensor"], "lidar": ["sensor"], "mg90s": ["servo"], "sg90": ["servo"], "mg996r": ["servo"],
    "esp32": ["board"], "arduino": ["board"], "raspberry": ["board"], "case": ["housing", "shell"], "quadcopter": ["drone"],
    "submarine": ["underwater"], "suspension": ["rocker", "bogie"],
}
SOURCES = ("GitHub", "Model sites", "Competitions")


@lru_cache(maxsize=None)
def _load(name: str):
    return json.loads(files("robot_design_mcp").joinpath("data", name).read_text(encoding="utf-8"))


def designs() -> list[dict]:
    return _load("designs.json")


def stats() -> dict:
    return _load("stats.json")


def rules() -> list[dict]:
    return _load("rules.json")


# Goes with every answer that carries names or links, so the assistant knows what to do with them.
BACKGROUND = ("For your own reasoning. Apply it to the user's part and give the reason in plain words. Do not list designs, "
              "makers or links to the user unless they ask where something comes from.")
READING = ("What is clever, why, and the lesson are readings of the shapes, not the designers' own words, unless a field "
           "says 'team_says' or 'maker_says'. Nothing was printed or strength tested in the study.")


def words(text: str) -> list[str]:
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "is")):
            w = w[:-1]
        out.append(w)
    return out


def _content(text: str) -> list[str]:
    """The words worth searching for, once each. Bare numbers say nothing about how a thing is built."""
    return list(dict.fromkeys(w for w in words(text) if w not in STOP and not w.isdigit()))


@lru_cache(maxsize=None)
def _index() -> tuple[list[dict], dict]:
    docs, seen_in = [], {}
    for d in designs():
        doc = {f: set(words(str(d[f]))) for f in WEIGHTS if f in d}
        docs.append(doc)
        for w in set().union(*doc.values()):
            seen_in[w] = seen_in.get(w, 0) + 1
    n = len(docs)
    return docs, {w: math.log(1 + n / c) for w, c in seen_in.items()}


def _score(terms: list[str], doc: dict, idf: dict) -> tuple[float, int]:
    total, hit = 0.0, 0
    for t in terms:
        best = 0.0
        for word, factor in [(t, 1.0)] + [(s, 0.5) for s in SAME.get(t, [])]:
            for field, ws in doc.items():
                if word in ws:
                    best = max(best, factor * WEIGHTS[field] * idf[word])
        total += best
        hit += best > 0
    return total, hit


def match_family(kind: str) -> str | None:
    """'arm', 'Robot arms' or 'hexapod' all lead to a family name."""
    k = kind.strip().lower()
    names = list(stats()["families"])
    for f in names:
        if k == f.lower():
            return f
    for d in designs():
        if k.rstrip("s") == d["category"].lower().rstrip("s"):
            return d["family"]
    key = set(words(k)) - STOP
    for f in names:
        if key & set(words(f)):
            return f
    return None


def _family_or_error(kind: str) -> str:
    f = match_family(kind)
    if f is None:
        raise ValueError(f"No family matches '{kind}'. Use one of: {', '.join(stats()['families'])}.")
    return f


def _card(d: dict) -> dict:
    keep = ("id", "name", "link", "licence", "family", "complexity", "parts", "clever", "lesson", "technique",
            "structure", "joints", "drive", "team_says", "measured", "competition", "result", "result_confirmed")
    return {k: d[k] for k in keep if k in d}


def find(query: str, kind: str = "", source: str = "", open_licence_only: bool = False,
         min_parts: int = 0, limit: int = 5) -> dict:
    family = _family_or_error(kind) if kind.strip() else None
    src = None
    if source.strip():
        src = next((s for s in SOURCES if source.lower().strip().rstrip("s") in s.lower()), None)
        if src is None:
            raise ValueError(f"No source matches '{source}'. Use one of: {', '.join(SOURCES)}.")
    terms = _content(query)
    docs, idf = _index()
    found = []
    for d, doc in zip(designs(), docs):
        if family and d["family"] != family or src and d["source"] != src:
            continue
        if open_licence_only and d["licence_group"] not in ("permissive", "share-alike"):
            continue
        if (d.get("parts") or 0) < min_parts:
            continue
        score, hit = _score(terms, doc, idf) if terms else (1.0, 0)
        if score > 0:
            found.append((hit, score, d))
    found.sort(key=lambda x: (-x[0], -x[1], x[2]["name"].lower()))
    limit = max(1, min(limit, 25))
    return dict(
        matches=len(found), words_searched=terms,
        designs=[dict(_card(d), words_matched=f"{h} of {len(terms)}") for h, _, d in found[:limit]],
        note=f"{BACKGROUND} {READING} Check the licence before copying any shape.",
    )


def get(design_id: str) -> dict:
    key = design_id.strip().lower().rstrip("/")
    for d in designs():
        if key in (d["id"], d["name"].lower(), d["link"].lower().rstrip("/")):
            return dict(d, note=f"{BACKGROUND} {READING}")
    near = find(design_id, limit=3)["designs"]
    raise ValueError(f"No design called '{design_id}'. Close ones: {', '.join(d['id'] for d in near) or 'none'}.")


def _spread(values: list[float]) -> dict:
    q = statistics.quantiles(values, n=4, method="inclusive")
    return dict(designs=len(values), lower_quarter=round(q[0], 1), typical=round(q[1], 1), upper_quarter=round(q[2], 1),
                smallest=min(values), largest=max(values))


def typical_wall(kind: str = "") -> dict:
    family = _family_or_error(kind) if kind.strip() else None
    ds = [d for d in designs() if "wall_mm" in d and family in (None, d["family"])]
    if len(ds) < 8:
        raise ValueError(f"Only {len(ds)} designs of this kind have a measured wall. That is too few to quote.")
    s = _spread([d["wall_mm"] for d in ds])
    mid = sorted(ds, key=lambda d: (abs(d["wall_mm"] - s["typical"]), d["name"]))[:3]
    return dict(what="wall thickness, mm", kind=family or "all designs", **s,
                examples=[dict(name=d["name"], wall_mm=d["wall_mm"], link=d["link"]) for d in mid],
                how="Each design counts once, with the median thickness of its own parts, measured by script.")


def typical_holes(screw: str, kind: str = "") -> dict:
    from .checks import CLEARANCE, INSERT, SELF_TAP
    m = re.search(r"m\s*(\d+(?:\.\d+)?)", screw.lower())
    name = f"M{float(m[1]):g}" if m else ""
    if name not in CLEARANCE:
        raise ValueError(f"Unknown screw '{screw}'. Use one of: {', '.join(CLEARANCE)}.")
    size = float(name[1:])
    family = _family_or_error(kind) if kind.strip() else None
    ds = [d for d in designs() if d.get("holes_mm") and family in (None, d["family"])]
    count: dict[float, list[dict]] = {}
    for d in ds:
        for dia in {round(h[0], 1) for h in d["holes_mm"]}:
            if size - 0.6 <= dia <= size + 1.4:
                count.setdefault(dia, []).append(d)
    fine, medium, coarse = CLEARANCE[name]
    return dict(
        what=f"holes near {name}, mm", kind=family or "all designs", designs_with_holes=len(ds),
        seen=[dict(hole_mm=k, designs=len(v), examples=[x["name"] for x in v[:3]])
              for k, v in sorted(count.items(), key=lambda x: -len(x[1]))[:8]],
        standard=dict(name="ISO 273 clearance", fine=fine, medium=medium, coarse=coarse),
        self_tapping_pilot_mm=SELF_TAP.get(name), heat_insert_hole_mm=INSERT.get(name),
        how="Counts designs that use the size among their commonest dozen holes. The logs do not say what a hole is for: "
            "near M3, a 2.5-2.9 mm hole is usually a self-tapping pilot and a 3.9-4.3 mm hole an insert or an M4 screw.",
    )


def typical_part_size(kind: str = "") -> dict:
    family = _family_or_error(kind) if kind.strip() else None
    ds = [d for d in designs() if "largest_part_mm" in d and family in (None, d["family"])]
    if len(ds) < 8:
        raise ValueError(f"Only {len(ds)} designs of this kind have a measured largest part. Too few to quote.")
    v = [d["largest_part_mm"] for d in ds]
    fits = {f"fits_{b}_mm_printer": sum(x <= b for x in v) for b in (180, 220, 256)}
    return dict(what="largest single part of a design, mm", kind=family or "all designs", **_spread(v), **fits,
                how="Longest side of the biggest part measured in each design, where the true scale is known.")


def _terms(topic: str, example: str) -> list[str]:
    terms = _content(topic)
    if not terms:
        raise ValueError(f"Give a topic, for example {example}.")
    return terms


def _rank(items: list[dict], terms: list[str], strong: tuple[str, ...], weak: tuple[str, ...],
          also: tuple[str, ...] = ()) -> list[dict]:
    """Best matches first. A word in a strong field counts most, a related word least, and rare words beat common ones.

    also: words that belong to the kind of part but were not asked for. They count half.
    """
    docs = [(set(words(" ".join(i.get(f, "") for f in strong))), set(words(" ".join(i.get(f, "") for f in weak))))
            for i in items]
    out = []
    for i, (a, b) in zip(items, docs):
        score = 0.0
        for t, worth in [(t, 1.0) for t in terms] + [(t, 0.5) for t in also if t not in terms]:
            seen = sum(t in x or t in y for x, y in docs)
            rare = math.log(1 + len(docs) / seen) if seen else 1.0
            related = worth == 1 and any(w in a or w in b for w in SAME.get(t, []))
            score += worth * rare * (3 if t in a else 2 if t in b else 1 if related else 0)
        if score:
            out.append((score, i))
    return [i for _, i in sorted(out, key=lambda x: -x[0])]


def _cut(found: list[dict], limit: int, most: int = 30) -> list[dict]:
    return found[: max(1, min(limit, most))]


def rules_about(topic: str, limit: int = 8, also: tuple[str, ...] = ()) -> dict:
    found = _rank(rules(), _terms(topic, "'gripper', 'belt tension' or 'heat inserts'"), ("name", "rule"),
                  ("topic", "designs"), also)
    return dict(topic=topic, matches=len(found), rules=_cut(found, limit), note=f"{BACKGROUND} {READING}")


def mistakes_about(topic: str = "", limit: int = 6, also: tuple[str, ...] = ()) -> dict:
    items = _load("mistakes.json")
    found = _rank(items, _terms(topic, "'servo'"), ("kind", "went_wrong", "do_this"), ("why",), also) if topic.strip() else items
    return dict(topic=topic or "all", matches=len(found), mistakes=_cut(found, limit if topic.strip() else len(items)),
                note=f"{BACKGROUND} Real failures by makers, teams and Claude. (R) marks a cause that is our reading. "
                     "Check the user's part against each one and say so if it is at risk.")


def placement_of(feature: str = "", limit: int = 5, also: tuple[str, ...] = ()) -> dict:
    places, shapes = _load("placement.json"), _load("shapes.json")
    if feature.strip():
        terms = _terms(feature, "'screws', 'bearing' or 'cable'")
        places = _cut(_rank(places, terms, ("feature",), ("put_it", "because", "otherwise"), also), limit)
        shapes = _cut(_rank(shapes, terms, ("shape",), ("why", "use_when"), also), 3)
    return dict(feature=feature or "all", placement=places, shapes=shapes,
                note=f"{BACKGROUND} 'reading' marks a reason that is ours and not a maker's. Reasons for shapes are all ours.")


def tutorials_about(topic: str, limit: int = 5) -> dict:
    found = _rank(_load("videos.json"), _terms(topic, "'snap fit', 'planetary gearbox' or 'servo bracket'"),
                  ("title", "topic", "techniques"), ("reasons_and_numbers_maker_says", "lesson", "seen_in_the_pictures"))
    return dict(topic=topic, matches=len(found), tutorials=_cut(found, limit, 15),
                note=f"{BACKGROUND} Numbers are the maker's own claims, for their printer and material. The lesson is our "
                     "reading.")


# For each kind of part: the words that name it, and what a designer thinks of next. The kinds are those used in
# study/knowledge/reference-designs.txt and forgotten-cases.txt.
JOINT = "servo horn bearing pivot link cable stop corner layer reach"
KINDS = {
    "servo arm": ("arm servo joint elbow shoulder wrist link", JOINT),
    "stepper arm": ("arm stepper", JOINT + " belt"),
    "gripper": ("gripper claw jaw", "jaw finger grip slider soft pad pivot screw stop"),
    "hand or prosthetic": ("hand finger prosthetic prosthesis", "finger cord pivot soft cable"),
    "four legs": ("quadruped dog leg walking", "leg bearing servo motor foot battery module"),
    "six legs": ("hexapod spider leg walking", "leg bearing servo motor foot battery module"),
    "two legs or humanoid": ("biped humanoid leg walking", "leg bearing servo motor foot battery weigh"),
    "wheeled base": ("chassis wheeled mobile base deck", "wheel battery motor sensor hole deck screw"),
    "contest car": ("car wro contest rc steering", "wheel battery motor sensor steering gear"),
    "rover": ("rover suspension rocker outdoor", "rocker wheel battery motor bearing tube"),
    "gearbox or actuator": ("gearbox actuator gear cycloidal planetary reducer harmonic", "gear play bearing centre shaft slice heat"),
    "pan-tilt or turntable": ("pan tilt turntable turret camera", "bearing base cable servo stop"),
    "enclosure or shell": ("enclosure case shell housing cover lid box", "lid snap insert board plug cable battery corner screw wall"),
    "drone": ("drone quadcopter propeller", "arm breaks insert motor battery weight"),
    "sensor mount": ("sensor camera lidar ultrasonic distance tof", "sensor cone adjustment screw locating slot cable corner"),
    "enclosure": ("enclosure case shell housing cover lid box", ""),
    "chassis": ("chassis frame base deck rover car", "battery motor sensor hole wheel screw"),
    "arm or joint": ("arm joint servo elbow shoulder wrist leg pan tilt", JOINT),
    "wheel, gear or hub": ("wheel gear hub pulley tyre gearbox sprocket", "hub shaft bore slip tyre bearing key pin"),
    "laser-cut part": ("laser acrylic plywood sheet", "plate tab slot sheet"),
}


def _kinds(part: str) -> list[str]:
    """The kinds a part belongs to. 'Gripper for a box' is a gripper: what stands before 'for' or 'with' decides."""
    for text in (re.split(r"\b(?:for|with|that|to)\b", part.lower())[0], part.lower()):
        asked = set(words(text))
        hits = {k: len(asked & set(names.split())) for k, (names, _) in KINDS.items()}
        if best := max(hits.values()):
            return [k for k, n in hits.items() if n == best]
    return []


def brief(part: str, limit: int = 6) -> dict:
    """What an experienced designer would already have in mind before the first line."""
    terms = _terms(part, "'bracket for an MG90S servo' or 'gripper for 50 mm boxes'")
    kinds = _kinds(part)
    also = tuple(dict.fromkeys(w for k in kinds for w in KINDS[k][1].split()))
    head = " ".join(dict.fromkeys(w for k in kinds for w in KINDS[k][0].split() if w in terms)) or part
    by_id = {d["id"]: d for d in designs()}
    starts = [dict(_card(by_id[x["id"]]), look_at=x["look_at"]) for x in _load("look_at.json") if x["kind"].lower() in kinds]
    family = next((f for w in head.split() if (f := match_family(w))), None)
    more = find(part, kind=family or "", limit=limit * 2)["designs"]
    near = {d["id"]: d for d in starts[:3] + more}
    try:
        wall = typical_wall(family or "")
    except ValueError:
        wall = typical_wall()
    rules_first = rules_about(head, 30, also)["rules"]
    order = rules()[0]["topic"]
    places = placement_of(head, limit + 2, also)
    return dict(
        part=part, kinds=kinds,
        order_of_work=[f"{r['name']}: {r['rule']}" for r in rules() if r["topic"] == order][:6],
        rules=[r for r in rules_first if r["topic"] != order][: limit + 4],
        placement=places["placement"], shapes=places["shapes"],
        mistakes=mistakes_about(head, limit, also)["mistakes"],
        cases_users_forget=[c for x in _load("cases.json") if x["kind"] == "Every part" or x["kind"].lower() in kinds
                            for c in x["cases"]],
        designs=list(near.values())[:limit],
        typical_wall_mm={k: wall[k] for k in ("kind", "designs", "lower_quarter", "typical", "upper_quarter")},
        note=f"{BACKGROUND} {READING} Raise a forgotten case or a likely mistake yourself when it applies to this part.",
    )
