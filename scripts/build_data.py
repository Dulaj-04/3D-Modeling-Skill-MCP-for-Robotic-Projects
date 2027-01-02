#!/usr/bin/env python3
"""Turn the study logs into the data files the MCP server ships.

    python scripts/build_data.py

Reads study/. Writes src/robot_design_mcp/data/*.json and SOURCES.md. Nothing is typed in by hand here: every number in the README
comes from these outputs, and scripts/check_numbers.py compares the two.
"""
import collections
import csv
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "study"
DATA = ROOT / "src" / "robot_design_mcp" / "data"

# The logs use about 200 category words. The first pattern that fits decides the family, so the order matters.
FAMILIES = [
    ("Prosthetics and exoskeletons", r"exo|prosthe"),
    ("Drones", r"drone|flying|flapping|glider(?<!underwater glider)|bird(?! shaped)"),
    ("Underwater robots", r"underwater|fish|boat"),
    ("Competition robots", r"competition|combat|sumo|soccer|rescue line|robocon|robomaster|eurobot|\bfrc\b|\bwro\b|\brcj\b"
                           r"|^rescue$"),
    ("RC vehicles", r"^rc\b|steered car|steering of a small car|^car robot"),
    ("Humanoids", r"humanoid"),
    ("Walking robots", r"quadruped|hexapod|biped|legged|walk|robot dog|six legs|penguin|frog|jumping robot"),
    ("Rovers and tracked robots", r"rover|track(?!er)|stair climb|field robot|planting|mower"),
    ("Gearboxes and joints", r"actuator|drivetrain|gearbox|^joint|wheel or drivetrain|shoulder joint"),
    ("Grippers and hands", r"^(?!robot arm with).*(grip(?!per and cell)|\bhand\b|finger|claw)"),
    ("Robot arms", r"\barm\b|scara|gripper and cell"),
    ("Wheeled robots", r"wheel|mobile|balancing robot|line follower|^line$|maze|micromouse|mecanum|holonomic|delivery"
                       r"|serving|cleaning|warehouse|telepresence|home robot|teaching robot|drives in all"),
    ("Parallel and motion machines", r"parallel|delta|stewart|motion|camera mover|turret|pan.tilt|balancing table"
                                     r"|cable robot|two axis pointing|drawing robot"),
]
OTHER = "Other"


def family(category, log):
    c = category.lower()
    if log == "competitions" and c in ("wheeled", "line", "micromouse", "rescue"):
        return "Competition robots"
    if c in ("mobile robot with gripper", "line follower with gripper", "wheeled arm", "two arm mobile robot with lifting column"):
        return "Wheeled robots"
    if c in ("tool for a robot arm", "touch sensor for grippers"):
        return "Grippers and hands"
    return next((f for f, p in FAMILIES if re.search(p, c)), OTHER)


# How deeply a design was studied, in the same four words for all three logs.
DEPTHS = ("whole robot", "one module", "parts", "outside only")
DEPTH_TEXT = {
    "whole robot": "whole design seen together, pulled apart and cut open",
    "one module": "one main module seen together, pulled apart and cut open",
    "parts": "parts drawn and cut open or measured one by one; no assembled design in the files",
    "outside only": "simplified official model or preview pictures only",
}


def depth(log, r):
    if log == "github":
        return {"W": "whole robot", "M": "one module", "P": "parts"}[r["full_depth"]]
    if log == "model-sites":
        return {"full": "whole robot", "parts": "parts", "simplified shapes": "outside only",
                "previews only": "outside only"}[r["study_depth"]]
    return {"full": "whole robot", "module": "one module", "parts only": "parts"}[re.split(r"[:;,(]", r["study_depth"])[0].strip()]


CONFIRMED = "yes, by an outside or official source"


def rows(name):
    with open(STUDY / f"{name}.csv", encoding="utf-8-sig", newline="") as f:
        return [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def first_number(pattern, text):
    m = re.search(pattern, text)
    return float(m[1]) if m else None


def holes(log, r, github_holes):
    """[[diameter mm, how many], ...], commonest first.

    GitHub and model sites: every hole that was measured. Competitions: the eight commonest, which is what the log holds.
    """
    if log == "github":
        found = github_holes.get(r["link"], [])
    elif log == "model-sites":
        found = re.findall(r"([\d.]+) x(\d+)", r["all_hole_sizes_mm"])
    else:
        m = re.search(r"hole sizes ([^;]*)", r["measured"])
        found = re.findall(r"([\d.]+) mm x(\d+)", m[1]) if m else []
    count = collections.Counter()
    for d, n in found:
        count[round(float(d), 1)] += int(n)
    return [[d, n] for d, n in sorted(count.items(), key=lambda x: (-x[1], x[0]))]


def largest_part(text):
    m = re.search(r"largest part ([\d.]+)(?: x ([\d.]+) x ([\d.]+))? mm", text, re.I)
    return max(float(x) for x in m.groups() if x) if m else None


def licence_group(text):
    t = text.lower()
    if "none stated" in t:
        return "none stated"
    if t == "?":
        return "not clear"
    if "own licence text" in t or "see licence file" in t:
        return "own licence text"
    if re.search(r"\bnc\b|non-?commercial", t.replace("-", " ").replace("non commercial", "noncommercial")):
        return "non-commercial"
    if re.search(r"gpl|share alike|by-sa|cern-ohl(?!-p)|gnu|mpl", t):
        return "share-alike"
    return "permissive"


def make(log, r, github_holes):
    """One design as the server ships it: what is good about it and why, then how it is built and measured."""
    d = depth(log, r)
    g = dict(
        name=r["name"], link=r["link"], licence="not clear" if r["licence"] == "?" else r["licence"],
        licence_group=licence_group(r["licence"]),
        family=family(r["category"], log), category=r["category"], source=SOURCE[log],
        clever=r["clever"], lesson=r["lesson"], technique=r["technique"],
        structure=r["structure"], joints=r["joints"], drive=r["drive"], assembly=r["assembly"],
        measured=r["measured"], files_opened=int(r["files_opened"]), complexity=complexity(r["complexity"]),
        depth=d, studied=DEPTH_TEXT[d],
        wall_mm=first_number(r"(?:typical wall|Median wall sample) ([\d.]+) mm", r["measured"]),
        largest_part_mm=largest_part(r["measured"]),
        holes_mm=holes(log, r, github_holes)[:12],
    )
    if log == "github":
        g.update(parts=int(r["part_count"]), commit=r["commit"], seen_inside=r["full_look"])
    elif log == "competitions":
        g.update(parts=int(r["part_count"]), commit=r["commit"], how_modelled=r["how_modelled"],
                 competition=r["competition"], result=r["result"], result_confirmed=r["result_confirmed"],
                 result_source=r["result_source"], team_says=r["team_says"], team_says_source=r["team_says_source"],
                 why_it_may_have_done_well_our_reading=r["why_it_may_have_done_well_my_reading"])
    else:
        g.update(site=r["site"], designer=r["designer"], parts=int(r["own_part_count"]),
                 seen_inside=r["inside_when_cut"])
    if g["clever"] == "see technique":
        g["clever"] = g.pop("technique")
    for a, b in (("technique", "lesson"), ("technique", "clever"), ("clever", "lesson")):
        if g.get(a) and g.get(a) == g.get(b):
            del g[a]
    return {k: v for k, v in g.items() if v not in ("", None, [])}


SOURCE = {"github": "GitHub", "model-sites": "Model sites", "competitions": "Competitions"}


def complexity(v):
    return {"1": "simple", "2": "simple", "3": "medium", "4": "complex", "5": "complex"}.get(v, v)


def all_github_holes():
    out = collections.defaultdict(list)
    for r in rows("github-holes"):
        out[r["link"]].append((r["hole_mm"], r["count"]))
    return out


def quartiles(v):
    q = statistics.quantiles(v, n=4, method="inclusive")
    return [round(x, 1) for x in q]


def main():
    logs = {n: rows(n) for n in ("github", "model-sites", "competitions")}
    not_counted = {n: rows(f"{n}-rejected") for n in logs}
    gh = all_github_holes()
    designs = [make(n, r, gh) for n, rs in logs.items() for r in rs]
    links = [d["link"].rstrip("/").lower() for d in designs]
    assert len(set(links)) == len(links), "a link is counted twice"
    used = set()
    for d in designs:
        base = re.sub(r"[^a-z0-9]+", "-", d["name"].lower()).strip("-") or "design"
        n, d["id"] = 1, base
        while d["id"] in used:
            n += 1
            d["id"] = f"{base}-{n}"
        used.add(d["id"])
    assert len({d["id"] for d in designs}) == len(designs)

    walls = [d["wall_mm"] for d in designs if "wall_mm" in d]
    hole_sets = [{h[0] for h in holes(n, r, gh)} for n, rs in logs.items() for r in rs]
    hist = collections.Counter(h for hs in hole_sets for h in hs)
    fam = collections.Counter(d["family"] for d in designs)
    count = lambda key: dict(collections.Counter(d[key] for d in designs).most_common())
    stats = dict(
        designs=len(designs),
        files_opened=sum(d["files_opened"] for d in designs),
        not_counted=sum(len(v) for v in not_counted.values()),
        sources={d: dict(designs=sum(x["source"] == d for x in designs),
                         files_opened=sum(x["files_opened"] for x in designs if x["source"] == d))
                 for d in ("GitHub", "Model sites", "Competitions")},
        sites=dict(collections.Counter(d["site"] for d in designs if "site" in d).most_common()),
        not_counted_by_log={n: len(v) for n, v in not_counted.items()},
        families=dict(sorted(fam.items(), key=lambda x: (x[0] == OTHER, -x[1]))),
        families_by_source={f: {s: sum(d["family"] == f and d["source"] == s for d in designs)
                                for s in ("GitHub", "Model sites", "Competitions")} for f in fam},
        depth={k: sum(d["depth"] == k for d in designs) for k in DEPTHS},
        depth_by_source={s: {k: sum(d["depth"] == k and d["source"] == s for d in designs) for k in DEPTHS}
                         for s in SOURCE.values()},
        complexity={k: sum(d["complexity"] == k for d in designs) for k in ("simple", "medium", "complex")},
        files_in_projects={SOURCE[n]: sum(int(r["cad_files_in_project"]) for r in logs[n]) for n in ("github", "competitions")},
        holes_measured_github=sum(int(n) for v in gh.values() for _, n in v),
        competition_results=dict(collections.Counter(r["result_confirmed"] for r in logs["competitions"])),
        licence_groups=count("licence_group"),
        walls=dict(designs=len(walls), quartiles_mm=quartiles(walls)),
        walls_by_family={f: dict(designs=len(v), quartiles_mm=quartiles(v)) for f in stats_order(fam)
                         if len(v := [d["wall_mm"] for d in designs if d["family"] == f and "wall_mm" in d]) >= 8},
        holes=dict(designs=sum(map(bool, hole_sets)),
                   designs_with={f"{k:.1f}": hist[k] for k in sorted(hist) if 1.5 <= k <= 6.5}),
        median_parts={SOURCE[n]: statistics.median(d["parts"] for d in designs if d["source"] == SOURCE[n]) for n in logs},
        videos=video_numbers(),
    )
    know = knowledge(designs)
    stats.update(rules=len(know["rules"]), rule_topics=len({r["topic"] for r in know["rules"]}),
                 mistakes=len(know["mistakes"]), placements=len(know["placement"]))
    DATA.mkdir(parents=True, exist_ok=True)
    for name, data in dict(designs=designs, videos=videos(), stats=stats, **know).items():
        (DATA / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1 if name == "stats" else 0) + "\n",
                                           encoding="utf-8")
    sources_page(designs)
    print(json.dumps({k: v for k, v in stats.items()}, indent=1))


def stats_order(fam):
    return sorted(fam, key=lambda f: (f == OTHER, -fam[f]))


def videos():
    """What each tutorial's maker does and why, in the maker's own claims."""
    keep = dict(title="title", channel="channel", url="link", topic="topic", software="software", techniques="techniques",
                reasons_and_numbers="reasons_and_numbers_maker_says", rule_for_modeling_by_agent="lesson",
                what_the_picture_adds="seen_in_the_pictures", correction_after_viewing="correction")
    return [{new: r[old] for old, new in keep.items() if r[old] not in ("", "-")} for r in rows("youtube")]


def video_numbers():
    rs = rows("youtube")
    t = (STUDY / "youtube-lessons.md").read_text(encoding="utf-8")
    t = t[t.index("| Subject"):].split("\n\n")[0]
    subjects = {a: int(n) for a, n in re.findall(r"^\| ([^|]+) \| (\d+) \|$", t, re.M)}
    assert sum(subjects.values()) == len(rs), "the subject table in youtube-lessons.md does not add up"
    return dict(subjects=subjects, studied=len(rs), channels=len({r["channel"] for r in rs}), left_out=len(rows("youtube-rejected")),
                transcript_read=sum("transcript" in r["how_studied"] for r in rs),
                frames_viewed=sum(int(r["frames_viewed"] or 0) for r in rs),
                transcript_and_frames=sum("transcript" in r["how_studied"] and int(r["frames_viewed"] or 0) > 0 for r in rs))


def knowledge(designs):
    """The merged rules, mistakes, placement reasons, shapes, forgotten cases and starting designs."""
    table = lambda name: rows(f"knowledge/{name}")
    lines = lambda name: [x.split("|") for x in (STUDY / "knowledge" / f"{name}.txt").read_text(encoding="utf-8").splitlines()
                          if x.strip() and not x.startswith("#")]
    key = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())

    def find_design(text):
        """'QBi_cad' or 'hexapod-robot [Akrobate]' to one design. Stops if it is not exactly one."""
        m = re.match(r"(.*) \[(.+)\]$", text)
        name, owner = (m[1], m[2].lower()) if m else (text, "")
        ds = [d for d in designs if owner in d["link"].lower()]
        hit = [d for d in ds if key(d["name"]) == key(name)] or [d for d in ds if key(name) in key(d["name"] + d["link"])]
        assert len(hit) == 1, f"'{text}' fits {len(hit)} designs"
        return hit[0]

    drop_empty = lambda d: {k: v for k, v in d.items() if v}
    return dict(
        rules=[drop_empty(dict(id=r["id"], topic=r["topic"], name=r["name"], rule=r["rule"],
                               designs=r["example_designs"], videos=r["video_channels"],
                               other_source=r["other_source"])) for r in table("merged-rules")],
        mistakes=[dict(kind=r["group"], went_wrong=r["what_went_wrong"], why=r["why"], do_this=r["do_this_instead"],
                       source=r["source"]) for r in table("mistakes")],
        placement=[dict(feature=r["feature"], put_it=r["put_it"], because=r["because"], otherwise=r["otherwise"],
                        source=r["reason_from"]) for r in table("placement-reasons")],
        shapes=[dict(shape=a, why=b, use_when=c, seen_in=re.sub(r"@(@|[\w-]{11})", "", d)) for a, b, c, d in lines("shapes")],
        cases=[dict(kind=a, cases=re.split(r"(?<=[.?]) ", b)) for a, b in lines("forgotten-cases")],
        look_at=[dict(kind=a, id=find_design(b)["id"], look_at=c) for a, b, c in lines("reference-designs")],
    )


def sources_page(designs):
    cell = lambda s: s.replace("|", "\\|").replace("\n", " ")
    out = ["# Sources", "",
           f"All {len(designs)} designs behind this project, with the licence each one states. Thank you to everyone who "
           "shared their work.", "",
           "This repository holds notes and measurements about these designs. It holds none of their CAD files and none "
           "of their pictures. The licence column is what we read at the time of the study, so check the original page "
           "before you reuse anything. \"None stated\" means you need the author's permission.", "",
           "If one of these is yours and you want a correction or removal, please open an issue.", ""]
    for s in ("GitHub", "Model sites", "Competitions"):
        ds = sorted((d for d in designs if d["source"] == s), key=lambda d: d["name"].lower())
        out += [f"## {s} ({len(ds)})", "", "| Design | By | Kind | Licence |", "|---|---|---|---|"]
        for d in ds:
            by = d.get("designer") or (d["link"].split("/")[3] if len(d["link"].split("/")) > 3 else "")
            out.append(f"| [{cell(d['name'])}]({d['link']}) | {cell(by)} | {d['family']} | {cell(d['licence'])} |")
        out.append("")
    (ROOT / "SOURCES.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
