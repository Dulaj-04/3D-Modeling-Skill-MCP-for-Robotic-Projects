#!/usr/bin/env python3
"""Draw every chart and diagram in the README from stats.json.

    python scripts/make_images.py            # needs Google Chrome or Chromium

Charts come in a light and a dark version. The numbers are read from
src/robot_design_mcp/data/stats.json, never typed in here.
"""
import base64
import json
import shutil
import subprocess
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images"
S = json.loads((ROOT / "src" / "robot_design_mcp" / "data" / "stats.json").read_text(encoding="utf-8"))
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
MODES = {
    "light": dict(bg="#ffffff", ink="#191919", soft="#666666", grid="#e6e6e6", panel="#f5f6f8", line="#c9ced6",
                  blue="#257de0", orange="#f47230", aqua="#00b894", quiet="#b9bfc8", on="#ffffff"),
    "dark": dict(bg="#191919", ink="#efefef", soft="#a6a6a6", grid="#333333", panel="#242629", line="#4a4f57",
                 blue="#338ced", orange="#e76624", aqua="#00a888", quiet="#5d636c", on="#ffffff"),
}
SOURCES = ("GitHub", "Model sites", "Competitions")


def text(x, y, s, c, size=15, fill="ink", anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c.get(fill, fill)}" text-anchor="{anchor}" '
            f'font-weight="{weight}" style="font-variant-numeric:tabular-nums">{escape(str(s))}</text>')


def bar(x, y, w, h, fill, end=True):
    """Horizontal bar, rounded only at the data end."""
    r = min(4, w / 2) if end else 0
    return (f'<path d="M{x:.1f},{y} h{w - r:.1f} q{r},0 {r},{r} v{h - 2 * r} q0,{r} -{r},{r} h-{w - r:.1f} z" '
            f'fill="{fill}"/>')


def head(title, sub, c):
    return text(32, 46, title, c, 23, weight=650) + text(32, 72, sub, c, 15, "soft")


def legend(items, y, c, x=32):
    out = ""
    for label, col in items:
        out += f'<rect x="{x}" y="{y - 11}" width="12" height="12" rx="3" fill="{col}"/>' + text(x + 19, y, label, c, 14, "soft")
        x += 19 + 8.0 * len(label) + 26
    return out


def families(c):
    f, by = S["families"], S["families_by_source"]
    cols = dict(zip(SOURCES, (c["blue"], c["orange"], c["aqua"])))
    k = 560 / max(f.values())
    y, out = 132, head(f"What was studied: {S['designs']:,} robotics designs", "Designs by kind and by where they were found", c)
    out += legend([(f"{s} ({S['sources'][s]['designs']})", cols[s]) for s in SOURCES], 104, c)
    for name, n in f.items():
        x = 262
        out += text(248, y + 17, name, c, 15, anchor="end")
        parts = [(s, by[name][s]) for s in SOURCES if by[name][s]]
        for i, (s, v) in enumerate(parts):
            last = i == len(parts) - 1
            out += bar(x, y, v * k - (0 if last else 2), 24, cols[s], last)
            x += v * k
        out += text(x + 9, y + 17, n, c, 15, weight=600)
        y += 34
    return 900, y + 14, out


def funnel(c):
    looked = S["designs"] + S["not_counted"]
    k = 836 / looked
    a = S["designs"] * k
    n = S["not_counted_by_log"]
    out = head(f"{looked:,} designs looked at, {S['designs']:,} counted",
               "Every design left out is listed too, with the reason", c)
    out += bar(32, 100, a - 2, 64, c["blue"], False) + bar(32 + a, 100, S["not_counted"] * k, 64, c["quiet"])
    out += text(52, 141, f"{S['designs']:,} counted", c, 22, "on", weight=650)
    out += text(32 + a + 20, 141, f"{S['not_counted']} left out", c, 22, weight=650)
    out += text(32, 194, "Counted: files opened, parts measured, pictures looked at, notes written", c, 14, "soft")
    out += text(32, 218, "Left out: too few own parts, copies, off topic, or CAD made by an AI model "
                         f"(GitHub {n['github']}, model sites {n['model-sites']}, competitions {n['competitions']})",
                c, 14, "soft")
    return 900, 242, out


def files_opened(c):
    out = head(f"{S['files_opened']:,} design files opened", "Files opened per source. Model sites often share a "
               "whole robot as one file", c)
    k, y = 600 / max(v["files_opened"] for v in S["sources"].values()), 100
    for s in SOURCES:
        v = S["sources"][s]
        out += text(138, y + 21, s, c, 15, anchor="end") + bar(152, y, v["files_opened"] * k, 30, c["blue"])
        out += text(162 + v["files_opened"] * k, y + 21, f"{v['files_opened']:,}", c, 15, weight=600)
        y += 42
    return 900, y + 16, out


def holes(c):
    h = S["holes"]
    keys = [f"{x / 10:.1f}" for x in range(24, 46)]
    top = max(h["designs_with"].get(k, 0) for k in keys)
    base, scale, step = 356, 210 / top, 38
    out = head("The holes real robots use around M3", f"How many designs use each hole size, of {h['designs']:,} "
               f"designs with measured holes", c)
    out += f'<line x1="32" x2="868" y1="{base}" y2="{base}" stroke="{c["line"]}"/>'
    for i, k in enumerate(keys):
        v, x = h["designs_with"].get(k, 0), 32 + i * step
        t = v * scale
        hot = k in ("3.2", "3.4")
        fill = c["orange"] if hot else c["blue"]
        r = min(4, t)
        out += (f'<path d="M{x + 4},{base} v-{t - r:.1f} q0,-{r:.1f} {r:.1f},-{r:.1f} h{step - 8 - 2 * r:.1f} q{r:.1f},0 '
                f'{r:.1f},{r:.1f} v{t - r:.1f} z" fill="{fill}"/>')
        out += text(x + step / 2, base - t - 7, v, c, 13, "ink" if hot else "soft", "middle", 650 if hot else 400)
        out += text(x + step / 2, base + 20, k, c, 13, "ink" if hot else "soft", "middle", 650 if hot else 400)
    out += text(450, base + 44, "Hole diameter in mm", c, 14, "soft", "middle")
    out += legend([("3.2 and 3.4 mm: free M3 screw (ISO 273 fine and medium)", c["orange"]), ("Other sizes", c["blue"])],
                  104, c)
    return 900, base + 62, out


def walls(c):
    w = S["walls_by_family"]
    names = sorted((n for n in w if n != "Other"), key=lambda n: -w[n]["quartiles_mm"][1])
    x0, k, y = 262, 66, 128
    X = lambda mm: x0 + mm * k
    lo, mid, hi = S["walls"]["quartiles_mm"]
    out = head("How thick real robot parts are", f"Typical wall per design, measured by script in "
               f"{S['walls']['designs']} designs. Bar: middle half. Dot: middle design", c)
    bottom = y + 34 * (len(names) + 1)
    out += text(812, y - 14, "middle", c, 13, "soft", "end") + text(868, y - 14, "designs", c, 13, "soft", "end")
    for mm in range(0, 8):
        out += f'<line x1="{X(mm)}" x2="{X(mm)}" y1="{y - 14}" y2="{bottom}" stroke="{c["grid"]}"/>'
        out += text(X(mm), bottom + 20, mm, c, 13, "soft", "middle")
    for name, q, n, col in [("All designs", (lo, mid, hi), S["walls"]["designs"], c["orange"])] + \
            [(m, w[m]["quartiles_mm"], w[m]["designs"], c["blue"]) for m in names]:
        out += text(248, y + 16, name, c, 15, anchor="end", weight=650 if name == "All designs" else 400)
        out += f'<rect x="{X(q[0]):.1f}" y="{y + 6}" width="{(q[2] - q[0]) * k:.1f}" height="10" rx="4" fill="{col}" opacity="0.45"/>'
        out += f'<circle cx="{X(q[1]):.1f}" cy="{y + 11}" r="7" fill="{col}" stroke="{c["bg"]}" stroke-width="2"/>'
        out += text(812, y + 16, f"{q[1]:g} mm", c, 14, weight=600, anchor="end") + text(868, y + 16, n, c, 13, "soft", "end")
        y += 34
    out += text(X(3.5), bottom + 42, "Wall thickness in mm", c, 14, "soft", "middle")
    return 900, bottom + 60, out


def stacked(c, y, title, parts, shades):
    """One labelled bar cut into shares, with its own legend under it."""
    total, x = sum(v for _, v in parts), 32
    out = text(32, y, title, c, 16, weight=600)
    k = 836 / total
    parts = [(p, s) for p, s in zip(parts, shades) if p[1]]
    for i, ((label, v), shade) in enumerate(parts):
        last = i == len(parts) - 1
        out += bar(x, y + 14, v * k - (0 if last else 2), 40, shade, last)
        ink = "on" if shade == c["blue"] or (shade == c["quiet"] and c["bg"] != "#ffffff") else "#191919"
        if v * k > 24:
            out += text(x + v * k / 2, y + 40, v, c, 16, ink, "middle", 650)
        x += v * k
    return out


def key(c, y, labels, shades):
    out, x = "", 32
    for label, shade in zip(labels, shades):
        out += f'<rect x="{x}" y="{y - 11}" width="12" height="12" rx="3" fill="{shade}"/>' + text(x + 18, y, label, c, 13.5, "soft")
        x += 18 + 6.9 * len(label) + 22
    return out


def depth(c):
    d, shades = S["depth"], [c["blue"], c["orange"], c["aqua"], c["quiet"]]
    out = head("How deeply each design was studied", f"{d['whole robot']} of {S['designs']:,} were seen as a whole, pulled "
               "apart and cut open", c)
    out += key(c, 104, ["Whole design, pulled apart and cut open", "One main module that way", "Part by part",
                        "Outside only"], shades)
    y = 140
    for s in SOURCES:
        out += stacked(c, y, f"{s} ({S['sources'][s]['designs']})", list(S["depth_by_source"][s].items()), shades)
        y += 86
    return 900, y - 8, out


def results(c):
    r, shades = S["competition_results"], [c["blue"], c["orange"], c["aqua"], c["quiet"]]
    out = head("How well the contest results are proven", "Only the first group may be called a proven result", c)
    out += stacked(c, 112, f"Robots from competitions ({S['sources']['Competitions']['designs']})", [
        ("", r["yes, by an outside or official source"]), ("", r["no, stated only by the team or maker"]),
        ("", r["team result, not this exact version"]), ("", r["no result found, not called a winner"])], shades)
    out += key(c, 190, ["Confirmed by an outside source", "Stated only by the team", "Team did well, other version",
                        "No result found"], shades)
    return 900, 214, out


def tutorials(c):
    v = S["videos"]
    out = head(f"{v['studied']} modelling tutorials from {v['channels']} channels", "Videos per subject", c)
    k, y = 520 / max(v["subjects"].values()), 100
    for name, n in v["subjects"].items():
        out += text(318, y + 17, name, c, 15, anchor="end") + bar(332, y, n * k, 24, c["blue"])
        out += text(341 + n * k, y + 17, n, c, 15, weight=600)
        y += 34
    return 900, y + 14, out


def lines(x, y, items, c, size=14, fill="soft", gap=20, anchor="start"):
    return "".join(text(x, y + i * gap, s, c, size, fill, anchor) for i, s in enumerate(items))


def procedure(c):
    steps = [("Ask", ["What it holds, loads,", "space, printer"], None),
             ("Check", ["Photo and datasheet", "of every bought part"], None),
             ("Line art", ["One plain drawing:", "\u201cis this what you mean?\u201d"], "You approve"),
             ("Sizes", ["Every hole, gap and wall,", "each with its source"], None),
             ("Sketch", ["To scale, with every", "size written on it"], "You approve"),
             ("Build", ["3D model, checks,", "STEP and STL files"], None)]
    out = head("How a part gets made", "Nothing is drawn in 3D before you have said yes twice", c)
    w, g, y = 262, 25, 104
    for i, (name, body, gate) in enumerate(steps):
        x, yy = 32 + (i % 3) * (w + g), y + (i // 3) * 148
        edge = c["orange"] if gate else c["line"]
        out += f'<rect x="{x}" y="{yy}" width="{w}" height="116" rx="10" fill="{c["panel"]}" stroke="{edge}" stroke-width="{2 if gate else 1}"/>'
        out += text(x + 18, yy + 34, f"{i + 1}", c, 19, "soft", weight=500) + text(x + 40, yy + 34, name, c, 19, weight=650)
        if gate:
            out += f'<rect x="{x + w - 116}" y="{yy + 15}" width="100" height="26" rx="13" fill="{c["orange"]}"/>'
            out += text(x + w - 66, yy + 32.5, gate, c, 13.5, "#191919", "middle", 650)
        out += lines(x + 18, yy + 68, body, c, 15, gap=22)
        if i % 3 < 2:
            ax = x + w + 4
            out += f'<path d="M{ax},{yy + 58} h16 m-6,-5 l6,5 l-6,5" fill="none" stroke="{c["soft"]}" stroke-width="2"/>'
    return 900, 390, out


def architecture(c):
    def box(x, y, w, h, title, body, edge="line"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c["panel"]}" stroke="{c[edge]}" '
                f'stroke-width="{1 if edge == "line" else 2}"/>' + text(x + 18, y + 32, title, c, 17, weight=650)
                + lines(x + 18, y + 58, body, c, 14.5, gap=21))

    def arrow(x1, y1, x2, y2):
        horiz = y1 == y2
        a = f"m-6,-5 l6,5 l-6,5" if horiz else "m-5,-6 l5,6 l5,-6"
        b = f"m6,-5 l-6,5 l6,5" if horiz else "m-5,6 l5,-6 l5,6"
        return (f'<path d="M{x1},{y1} L{x2},{y2} {a} M{x1},{y1} {b}" fill="none" stroke="{c["soft"]}" stroke-width="2"/>')
    out = head("How the pieces fit together", "This repository is the two outlined boxes. Drawing stays in your CAD program", c)
    out += box(32, 104, 250, 122, "You", ["Describe the part, send", "photos, approve the", "two drawings"])
    out += box(325, 104, 250, 122, "AI agent", ["Claude, or another app", "that supports MCP"])
    out += box(618, 104, 250, 122, "CAD program", ["SolidCraft or FreeCAD,", "through its own MCP", "server"])
    out += box(32, 274, 393, 128, "The skill", ["How to work: what to ask, how to check a", "part, what to draw, what to test before", "export, and design rules for printing"], "blue")
    out += box(475, 274, 393, 128, "The MCP server", [f"What to know: {S['designs']:,} studied designs,", "rules, reasons, known mistakes, common", "sizes, your own parts, and checks"], "orange")
    out += arrow(286, 165, 321, 165) + arrow(579, 165, 614, 165)
    out += arrow(400, 230, 400, 270) + arrow(500, 230, 500, 270)
    return 900, 426, out


def hero_html():
    """The cover. Its picture of five robots comes from scripts/cover/render.mjs."""
    pic = base64.b64encode((OUT / "cover-robots.png").read_bytes()).decode()
    nums = [(f"{S['designs']:,}", "robotics designs studied"), (f"{S['files_opened']:,}", "design files opened"),
            (f"{S['depth']['whole robot']}", "seen whole and cut open"), (f"{S['videos']['studied']}", "tutorials studied")]
    cells = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums)
    return 1280, 760, f"""<style>
body{{margin:0;width:1280px;height:760px;font-family:{FONT};color:#eef2f6;background-color:#17212c;position:relative;overflow:hidden;
background-image:linear-gradient(#ffffff0a 1px,transparent 1px),linear-gradient(90deg,#ffffff0a 1px,transparent 1px);background-size:32px 32px}}
h1{{position:absolute;left:56px;top:100px;margin:0;font-size:54px;line-height:1.08;font-weight:700;letter-spacing:-1.2px;width:500px}}
p{{position:absolute;left:56px;top:300px;margin:0;font-size:24px;line-height:1.45;width:430px;color:#b9c6d3}}
p b{{display:block;font-size:28px;line-height:1.3;font-weight:600;color:#fff;margin-bottom:12px}}
.n{{position:absolute;left:0;right:0;bottom:0;height:136px;display:grid;grid-template-columns:repeat(4,1fr);align-items:center;
background:#0f1720;border-top:1px solid #ffffff1f}} .n div{{text-align:center;border-left:1px solid #ffffff1f}} .n div:first-child{{border:0}}
.n b{{display:block;font-size:52px;line-height:1.1;font-weight:700;color:#ff9a52;letter-spacing:-.8px}}
.n span{{font-size:22px;color:#c6d1dc}} img{{position:absolute;right:0;top:0;width:860px;height:640px}}
</style><img src="data:image/png;base64,{pic}"><h1>3D Modeling Skill &amp; MCP for Robotic Projects</h1>
<p><b>Let an AI agent, such as<br>Claude, design robot parts<br>in 3D.</b>You ask. It checks, sketches,<br>then builds the model in CAD.</p><div class="n">{cells}</div>"""


def shoot(chrome, html, w, h, target):
    with tempfile.TemporaryDirectory() as t:
        page = Path(t) / "p.html"
        page.write_text(f"<!DOCTYPE html><meta charset='utf-8'>{html}", encoding="utf-8")
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", f"--window-size={int(w)},{int(h)}",
                        f"--screenshot={target}", page.as_uri()], check=True, capture_output=True)


def main():
    chrome = next((p for n in ("google-chrome", "chromium", "chromium-browser", "chrome") if (p := shutil.which(n))), None)
    if not chrome:
        raise SystemExit("Google Chrome or Chromium is needed to draw the images.")
    OUT.mkdir(parents=True, exist_ok=True)
    w, h, html = hero_html()
    shoot(chrome, html, w, h, OUT / "hero.png")
    for fn in (families, funnel, files_opened, holes, walls, depth, results, tutorials, procedure, architecture):
        for mode, c in MODES.items():
            w, h, body = fn(c)
            svg = (f'<style>body{{margin:0;background:{c["bg"]}}}svg{{display:block}}</style><svg width="{w}" height="{h}" '
                   f'viewBox="0 0 {w} {h}" font-family="{FONT}">{body}</svg>')
            shoot(chrome, svg, w, h, OUT / f"{fn.__name__.replace('_', '-')}-{mode}.png")
    print(*sorted(p.name for p in OUT.iterdir()), sep="\n")


if __name__ == "__main__":
    main()
