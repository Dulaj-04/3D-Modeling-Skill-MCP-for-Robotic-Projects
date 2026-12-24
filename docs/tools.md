# MCP tools

The server answers from files inside the package. It makes no network calls. It reads a CAD file only when you give `study_file` its path, and writes one file: your parts list.

| Tool | Input | Answer |
|---|---|---|
| `design_brief` | `part`: the job in plain words | Start here. Rules, placement with reasons, known mistakes, forgotten cases, a typical wall and similar designs |
| `where_to_put` | optional `feature` | Where it belongs, why, what goes wrong otherwise, and why common shapes look as they do |
| `known_mistakes` | optional `topic` | What failed in real builds, why, and what to do instead |
| `tutorials` | `topic`, `limit` (up to 15) | What experienced makers do, their reasons and their numbers |
| `find_design` | `query`, optional `kind`, `source`, `open_licence_only`, `min_parts`, `limit` (up to 25) | Best matches: what is clever, the lesson, joints, structure, drive, licence and link |
| `get_design` | id, name or link | Every note on that design |
| `typical_size` | `what`: `wall`, `holes` or `largest_part`; optional `kind`, `screw` | The spread across designs, how many are behind it, and examples |
| `design_rules` | `topic`, `limit` (up to 30) | Merged rules, with example designs |
| `check_sheet` | a size sheet, see below | pass, fail, warn or not checked for each item |
| `study_file` | path to STEP, STL, 3MF, OBJ or PLY | Bodies, sizes, walls, holes, and how the wall compares |
| `my_parts` | optional `search` | Your saved servos, boards and screws |
| `save_part` | name, exact type, sizes, source, confirmed or not | Saves a part and shows what it replaced |

There is also a prompt, `design_a_part`, and two resources, `study://numbers` and `study://rules`.

Answers carry the names and links of designs and videos, with a note that asks the assistant to use them in the background and to name sources only when you ask.

Who said what stays visible in the fields: `team_says` and `reasons_and_numbers_maker_says` are the makers' claims. `clever`, `lesson` and `why_it_may_have_done_well_our_reading` are ours.

## The size sheet

Leave out what does not apply. All sizes in mm, holes as diameters, gaps per side.

```json
{
  "part": "distance sensor mount",
  "outer_mm": [54, 23, 42],
  "bed_mm": [220, 220, 250],
  "sizes": [{ "name": "sensor board width", "source": "needs_measuring", "bought_part": true }],
  "holes": [{ "name": "foot", "diameter_mm": 3.4, "screw": "M3", "plastic_around_mm": 5.5 }],
  "walls": [{ "name": "plate", "mm": 3, "carries_load": true }],
  "gaps": [{ "name": "lid", "per_side_mm": 0.25, "fit": "removable" }],
  "screws": [{ "name": "foot", "screw": "M3", "length_mm": 12, "clamped_mm": 8, "into": "nut", "room_beyond_mm": 10 }],
  "joints": [{ "name": "tilt", "supported_both_sides": true, "has_end_stop": true }]
}
```

`source` is one of `you_said`, `measured`, `datasheet_confirmed`, `datasheet`, `suggested`, `needs_measuring`, `unknown`. A bought part fails until its size is measured, confirmed or given by you.

Where the limits come from:

| Limit | From |
|---|---|
| Free screw holes | ISO 273 fine, medium and coarse |
| Nut heights | ISO 4032, and DIN 985 for lock nuts |
| Self-tapping and insert holes, plastic around a hole, gaps, walls | [The skill's printing guide](../skills/3d-modeling/references/fdm-design-rules.md) and the study |

It does not check strength, collisions or assembly order.

## Your parts list

Saved in `~/.robot-design-mcp/parts.json`. Set `ROBOT_DESIGN_HOME` to use another folder. A part you have not confirmed is shown as not confirmed.
