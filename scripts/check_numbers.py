#!/usr/bin/env python3
"""Fail if the README, the method page or the server quotes a number the logs do not support.

Every number of three digits or more in the two pages must be one this script worked out from the logs, or be on
the short list of numbers that come from somewhere else.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "src/robot_design_mcp/data/stats.json").read_text(encoding="utf-8"))
PAGES = ("README.md", "docs/how-it-was-studied.md")


def flat(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from flat(v)
    elif isinstance(x, list):
        for v in x:
            yield from flat(v)
    elif isinstance(x, (int, float)):
        yield float(x)


def main():
    problems = []
    rows = {n: list(csv.DictReader(open(ROOT / f"study/{n}.csv", encoding="utf-8-sig", newline="")))
            for n in ("github", "model-sites", "competitions")}
    if sum(map(len, rows.values())) != S["designs"]:
        problems.append("stats.json is out of date: run scripts/build_data.py")
    if sum(int(r["files_opened"]) for rs in rows.values() for r in rs) != S["files_opened"]:
        problems.append("files_opened in stats.json is out of date: run scripts/build_data.py")
    assert S["licence_groups"]["none stated"] == sum(r["licence"] == "none stated" for rs in rows.values() for r in rs)

    copies = sum(int(r["exact_copies_not_opened"]) for r in rows["github"])
    known = set(flat(S)) | {float(copies), float(S["videos"]["transcript_read"] - S["videos"]["transcript_and_frames"])} | {float(S["designs"] + S["not_counted"])}
    # 2026, 2027: dates. 100: servo SO-ARM100. 273, 985, 4032: standards.
    # 2028, 8045: notes and links in the Obsidian graph, counted from the notes, which are not in this repository.
    elsewhere = {2026.0, 2027.0, 273.0, 2028.0, 8045.0}
    for page in PAGES:
        t = (ROOT / page).read_text(encoding="utf-8")
        t = re.sub(r"""\]\([^)]*\)|https?://\S+|width="\d+%?"|SO-ARM\d+|NIH 3D""", " ", t)
        for m in re.finditer(r"(?<![\w.,-])(\d{1,3}(?:,\d{3})+|\d{3,}(?:\.\d+)?)(?![\w-])", t):
            v = float(m[1].replace(",", ""))
            if v not in known | elsewhere:
                problems.append(f"{page}: {m[1]} is not in the logs")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    g, m, v = S["sources"], S["median_parts"], S["videos"]
    confirmed = S["competition_results"]["yes, by an outside or official source"]
    must = [f"| {g[n]['designs']} | {g[n]['files_opened']:,} | {m[n]:.0f} own parts |" for n in g]
    must += [f"| **{S['designs']:,}** | robotics", f"| **{S['files_opened']:,}** | of their", f"| **{S['rules']}** | modelling",
             f"| **{S['depth']['whole robot']}** | designs seen whole", f"| **{v['studied']}** | modelling tutorials studied, from {v['channels']} channels",
             f"| **{g['Competitions']['designs']}** | designs from robot competitions, {confirmed} with a result confirmed",
             f"| **{S['not_counted']}** | more", f"{S['designs'] + S['not_counted']:,} designs looked at"]
    must += [f"{name} {n}" for name, n in list(v["subjects"].items())[:4]]
    must += [f"{v['transcript_read']} through the full transcript, {v['transcript_and_frames']} of those through still frames as well, "
             f"and {v['studied'] - v['transcript_read']} silent"]
    must += [f"{site} ({n})" for site, n in S["sites"].items()]
    must += [f"{name.lower() if name not in ('RC vehicles',) else name} {n}" for name, n in S["families"].items()]
    low, mid, high = S["walls"]["quartiles_mm"]
    must += [f"All designs: {mid:g} mm, middle half {low:g} to {high:g} mm"]
    must += [f"{k} mm" + tail for k, tail in (("3.0", f" is used in {S['holes']['designs_with']['3.0']} designs"),
                                               ("3.2", f" in {S['holes']['designs_with']['3.2']}"),
                                               ("3.4", f" in {S['holes']['designs_with']['3.4']}"))]
    method = (ROOT / "docs/how-it-was-studied.md").read_text(encoding="utf-8")
    must_method = [f"| {' | '.join(str(S['depth_by_source'][s][k]) for s in g)} | {S['depth'][k]} |" for k in S["depth"]]
    must_method += [f"{S['rules']} rules in {S['rule_topics']} topics", f"{v['left_out']} more were looked at"]
    problems += [f"how-it-was-studied.md should say: {x}" for x in must_method if x not in method]
    low_readme = readme.lower()
    problems += [f"README.md should say: {m}" for m in must if m.lower() not in low_readme]
    for f in ("pyproject.toml", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "src/robot_design_mcp/__init__.py"):
        if f"{S['designs']:,}" not in (ROOT / f).read_text(encoding="utf-8"):
            problems.append(f"{f} quotes an old number of designs")
    print("\n".join(problems) or f"Checked {len(PAGES)} pages: every number matches the logs.")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
