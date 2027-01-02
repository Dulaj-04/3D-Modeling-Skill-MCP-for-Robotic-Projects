<p align="center">
  <img src="docs/images/hero.png" alt="3D Modeling Skill &amp; MCP for Robotic Projects. Let an AI agent, such as Claude, design robot parts in 3D. A robot arm, a four-legged robot, a robot hand, a wheeled robot and a drone. 1,431 robotics designs studied, 81,523 design files opened, 875 seen whole and cut open, 200 tutorials studied." width="100%">
</p>

# 3D Modeling Skill & MCP for Robotic Projects

**Let an AI agent, such as Claude, design robot parts in 3D.**

You describe the part in plain words. The agent asks what it needs to know, shows you a sketch, and after your yes builds the 3D model in SolidCraft or FreeCAD. This repository holds the two things that help it do that well: a **skill**, which teaches it how to work, and an **MCP server**, which gives it knowledge from 1,431 real robotics designs.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/procedure-dark.png">
  <img src="docs/images/procedure-light.png" alt="Six steps: ask, check bought parts, line art you approve, sizes, detailed sketch you approve, build in 3D.">
</picture>

1. **You ask.** *"I need a mount for an ultrasonic sensor on the front of my robot."*
2. **The agent asks back.** Which sensor exactly? What does it screw to? Which printer? It looks up the datasheet of every bought part and checks the sizes with you.
3. **You approve two drawings.** First a plain one, to see that it understood you. Then one with every size on it.
4. **The agent builds the 3D model** in your CAD program, checks it, and exports STEP and STL files.

The two drawings look like this. Both come from the [sensor mount example](examples/sensor-mount-sketches).

| 1. "Is this what you mean?" | 2. Every size, before any 3D |
|:---:|:---:|
| <img src="examples/sensor-mount-sketches/1-line-art.png" alt="Plain line drawing of a sensor on a plate with a rib" width="380"> | <img src="examples/sensor-mount-sketches/2-detailed-sketch.png" alt="Dimensioned front, side and top views of the same sensor mount" width="440"> |

### Who does what

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/architecture-dark.png">
  <img src="docs/images/architecture-light.png" alt="You talk to an AI agent. It uses the skill, the MCP server and your CAD program.">
</picture>

| | Its job |
|---|---|
| **The skill** | The way of working: what to ask, what to check, what to draw, and when to wait for your yes |
| **The MCP server** | The knowledge: how real robots are built, where things go and why, common sizes and known mistakes. It also checks a size sheet and measures a CAD file |
| **The CAD program** | The drawing: SolidCraft or FreeCAD makes the 3D model, through its own MCP server |

## The knowledge base

Everything learned in the study is also kept as linked notes in [Obsidian](https://obsidian.md), a note-taking app. This is its graph. Each dot is one note and each line is a link between two notes: **2,028 notes and 8,045 links** on 2 January 2027. The pictures are from 24 December 2026, when it had 19 notes fewer.

<img src="docs/images/knowledge-graph.png" alt="Screenshot of the knowledge graph in Obsidian. Designs are grey, videos and channels purple, rules orange, placement reasons yellow, mistakes red, mechanisms green, robot types blue and contests turquoise." width="100%">

Closer in, you can follow one idea. The rule "Hold both ends" says that a servo joint needs a support on both sides. It links to robots that do it, the mechanisms it belongs to, and a maker who explains it:

<img src="docs/images/knowledge-graph-one-rule.png" alt="Close-up of selected notes. The rule Hold both ends links to SO-ARM100, hexapod-robot, LEAP Hand and me134, to servo joints, ball bearings in joints and snap fits, and to James Bruton with eight videos." width="100%">

The close-up shows selected notes, arranged by hand so that the names can be read. Links from designs and videos to mechanisms were found by a word search in the study notes, not checked one by one.

The notes themselves are not in this repository. The agent gets its answers from the MCP server, which is built on the same study.

## What is different from just asking an AI?

An AI agent with a CAD program can already draw a bracket. The question is whether it fits your servo.

| An AI on its own may | With this skill and MCP, the agent is told to |
|---|---|
| Start drawing right away | Ask first, and wait for your yes on two drawings |
| Guess the size of a servo or board | Use the datasheet, your photo and your own measurement |
| Pick hole and wall sizes from memory | Compare them with sizes measured in real robots |
| Put a screw where it looks right | Know why it belongs there, and what happens otherwise |
| Say that all is fine | Report each check as pass, fail or not checked |

This compares ways of working. We have not measured the two side by side yet.

## What it stands on

The knowledge comes from a study of real robots and of the people who model them.

| | |
|---|---|
| **1,431** | robotics designs studied: arms, grippers, walking robots, rovers, drones, prosthetics and more |
| **81,523** | of their design files opened |
| **875** | designs seen whole, pulled apart and cut open |
| **200** | modelling tutorials studied, from 123 channels |
| **247** | designs from robot competitions, 84 with a result confirmed by an outside source |
| **103** | modelling rules, merged so that nothing is said twice |
| **923** | more designs looked at and left out, each with the reason |

Every one of the 1,431 is [listed with its link and licence](SOURCES.md), so you can check the number yourself. Nothing has been printed yet: see [how far to trust this](#how-far-to-trust-this).

## Install

**Claude Code, skill and MCP together** (needs [uv](https://docs.astral.sh/uv/getting-started/installation/)):

```
/plugin marketplace add Dulaj-04/3D-Modeling-Skill-MCP-for-Robotic-Projects
/plugin install robot-design@robot-design
```

The first start downloads the tools that read CAD files, so it can take a few minutes. If the server shows as failed in `/mcp`, wait and reconnect.

<details>
<summary><b>Only the MCP server, in another MCP app</b></summary>

The server uses the open MCP standard, so other apps that support it should be able to connect. We have not tested them one by one.

Add this to the app's MCP settings:

```json
{
  "mcpServers": {
    "robot-design": {
      "command": "uvx",
      "args": ["--from", "robot-design-mcp[step] @ git+https://github.com/Dulaj-04/3D-Modeling-Skill-MCP-for-Robotic-Projects", "robot-design-mcp"]
    }
  }
}
```

Use `[mesh]` in place of `[step]` for a smaller download that reads STL but not STEP. Leave the brackets out if you don't need `study_file`.
</details>

<details>
<summary><b>Only the skill, in the Claude app</b></summary>

Zip the folder [`skills/3d-modeling`](skills/3d-modeling) and upload it in the skills settings.
</details>

**The CAD program:** connect [SolidCraft](https://github.com/tangency-labs/solidcraft), or FreeCAD with an MCP add-on. The agent builds the 3D model there. Then ask for a part: *"I need a mount for an ultrasonic sensor on the front of my robot."*

## What was studied

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/families-dark.png">
  <img src="docs/images/families-light.png" alt="Designs by kind: competition robots 261, robot arms 198, walking robots 174, wheeled robots 154, grippers and hands 97, gearboxes and joints 88, rovers and tracked robots 86, prosthetics and exoskeletons 75, drones 69, parallel and motion machines 52, humanoids 40, RC vehicles 37, underwater robots 36, other 64.">
</picture>

| Source | Designs | Design files opened | Typical size of a design |
|---|---:|---:|---|
| GitHub | 666 | 39,760 | 25 own parts |
| 3D model sites and open collections | 518 | 12,497 | 13 own parts |
| Robot competitions | 247 | 29,266 | 37 own parts |
| **Total** | **1,431** | **81,523** | |

The model sites are Sketchfab (225), GitLab (146), Thingiverse (95), MuJoCo Menagerie (21), Zenodo (18) and NIH 3D (13).

The competition set includes files from world champions: [TIGERs Mannheim](https://github.com/TIGERs-Mannheim/mechanics) and [ZJUNlict](https://github.com/ZJUNlict/Mechanics) in RoboCup soccer, [NimbRo-OP2](https://github.com/NimbRo/nimbro-op2) in humanoid soccer, and Greenbotics in the World Robot Olympiad.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/files-opened-dark.png">
  <img src="docs/images/files-opened-light.png" alt="Design files opened: GitHub 39,760, model sites 12,497, competitions 29,266.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/funnel-dark.png">
  <img src="docs/images/funnel-light.png" alt="2,354 designs looked at: 1,431 counted and 923 left out.">
</picture>

### How deeply

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/depth-dark.png">
  <img src="docs/images/depth-light.png" alt="GitHub: 405 designs seen whole, pulled apart and cut open, 84 as one main module, 177 part by part. Model sites: 297 whole, 201 part by part, 20 from the outside only. Competitions: 173 whole, 14 as one module, 60 part by part.">
</picture>

Opening a file is the start. For 875 designs, Claude put the whole thing together, pulled it apart and cut it open to see how the pieces hold each other. Where a maker shared only loose parts, those were studied one by one. On GitHub alone, 251,617 holes were measured.

Projects whose CAD was made by an AI model are not counted. Learning from them would mean learning from another AI's guesses.

### The tutorials

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/tutorials-dark.png">
  <img src="docs/images/tutorials-light.png" alt="200 modelling tutorials from 123 channels, by subject. Gears and reducers 35, mobile and walking robots 34, snaps, hinges, lids and part joining 32, robot arms 30.">
</picture>

A finished file shows what a designer did. A tutorial tells you why. So 200 videos by experienced makers were studied too, for their order of work, their reasons and their mistakes: 191 through the full transcript, 70 of those through still frames as well, and 9 silent ones through still frames alone. Each one is [listed with its link](study/youtube.csv).

## What the designs taught us

### Sizes that real robots use

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/walls-dark.png">
  <img src="docs/images/walls-light.png" alt="Typical wall thickness by kind of robot. All designs: 4 mm, middle half 3 to 5.5 mm. Arms 5.1 mm, drones 2.1 mm.">
</picture>

A typical robot part is about 4 mm thick. Arms and gearboxes go thicker, drones about half that.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/holes-dark.png">
  <img src="docs/images/holes-light.png" alt="Hole sizes near M3. 3.0 mm is used in 781 designs, 3.2 mm in 579 and 3.4 mm in 361.">
</picture>

For a free M3 screw, designers use 3.2 or 3.4 mm. The 3.0 mm holes are mostly tight fits, pins or holes to drill out. An M3 screw will not pass freely through a printed 3.0 mm hole.

### Techniques that keep coming back

| Problem | What good designs do | Seen in |
|---|---|---|
| Servo shafts wear and wobble | Hold every joint on both sides: horn on one, bearing or pin on the other | SO-ARM100, hexumi |
| Arms too heavy for their motors | Keep motors at the base and send motion out with rods, belts or cords | miniQuad, EEZYbotARM |
| Screws carry the load and loosen | Let teeth, tabs or a sunk horn shape carry the force, and use screws only to hold it closed | Cycloidal-Drive-Design, citro |
| Belts and tracks go slack | A slot in place of a hole, so tension can be set later | SCARA, Universal Tank Tracks |
| A long link bends | Metal or carbon tube for the length, printed joints at the ends | Sawppy, Delta-Robot |
| One worn spot ruins a big part | Make the piece that wears a small, separate one | Lobster Thumb, HOREA |

### Reasons, not just rules

| Where it goes | Why | What happens otherwise |
|---|---|---|
| Screws: spread wide, around the place where the parts want to open | A wide pattern resists tilting with less pull on each screw | The joint rocks, or the row of holes becomes a tear line |
| Snap: in the middle of a long wall, away from the corners | A wall bends most there | Near a corner the nub shears off |
| Two bearings on a shaft: as far apart as space allows | Distance turns bearing play into less wobble | The shaft wobbles |
| Sensor: placed first, with its view drawn as a solid | Its position decides what the robot can know | It looks at a wheel, the floor or over the wall |

**What strong competition teams do:** they model the field, the object and the size limit before the robot. They remove looseness in the model and don't try to fix it in software. They design each part so it can be swapped between runs.

The full write-ups: [GitHub](study/github-lessons.md), [model sites](study/model-sites-lessons.md), [competitions](study/competitions-lessons.md), [tutorials](study/youtube-lessons.md).

## The MCP tools

| Tool | Ask it |
|---|---|
| `design_brief` | "I need a gripper for a 50 mm box." The rules, reasons, known mistakes, forgotten cases and similar designs for that part, in one answer |
| `where_to_put` | "Where should the screws go, and why?" |
| `known_mistakes` | "What usually goes wrong with servo joints?" |
| `tutorials` | "How do experienced makers model a snap fit?" |
| `find_design` | "Show me arms with a belt-driven elbow and the motor at the base" |
| `get_design` | "Everything you noted about PincOpen" |
| `typical_size` | "How thick are drone parts?" or "What hole do robots use for M3?" |
| `design_rules` | "Rules for tensioning a belt" |
| `check_sheet` | "Check these sizes before we draw" |
| `study_file` | "Measure this STEP file and compare it with real robots" |
| `my_parts`, `save_part` | "Which servo did I confirm last time?" |

The agent uses all this in the background, like experience. It gives you the reason for a choice, not a reading list. Ask where something comes from and it will tell you.

It does not draw. Drawing stays in your CAD program. More in [docs/tools.md](docs/tools.md).

**A real answer from `check_sheet`,** for a sensor mount with three mistakes in it:

```text
Not ready to draw in 3D: 3 to fix.

fail         size 'sensor board width'   Not measured yet. Do not build a pocket or hole pattern from it.
fail         hole 'foot'                 3 mm is too tight for a free M3 screw. Use 3.4 mm.
fail         screw 'foot'                M3 x 10 is too short: 8 clamped + 2.4 nut + 1 thread showing = 11.4 mm. Use M3 x 12.
not checked  space limit                 Not given.
pass         wall 'plate'                3 mm is 7.5 lines of a 0.4 mm nozzle.
```

"Not checked" never counts as a pass.

## How far to trust this

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/results-dark.png">
  <img src="docs/images/results-light.png" alt="Results of the 247 competition designs: 84 confirmed by an outside source, 21 stated only by the team, 8 for another version of the robot, 134 with no result found.">
</picture>

- **Nothing here has been printed or strength tested yet.** The rules are common practice, not proof. Print a small fit test first.
- **The full procedure has been used on two real requests,** the [pick-and-place arm](examples/pick-and-place-arm) and the [six-axis box arm](examples/six-axis-box-arm), as far as a finished 3D model. Neither arm has been printed yet.
- **No AI model was trained on these designs.** They were studied: files opened and measured by script, pictures looked at, notes written by Claude.
- **Not every file would open.** Some CAD files are saved without a readable shape or need the maker's own program. The study pages count them and say why.
- **What a shape is for is a reading of it,** not the designer's own words, unless a note says "team says".
- **1,431 designs is not 1,431 robots.** The mix includes grippers, single joints, gearboxes, drones and RC cars.

The method, counting rules and all limits are in [docs/how-it-was-studied.md](docs/how-it-was-studied.md).

## Worked examples

- **[Pick-and-place arm](examples/pick-and-place-arm):** a test of the skill and MCP server on a real request, from line art and sketch to a model built in SolidCraft. Its page lists what passed, what failed and what is not done. Not printed yet.
- **[Six-axis box arm](examples/six-axis-box-arm):** a one-third model of a factory-style arm for cardboard boxes. Its page shows every part, the thinking behind the design and what went wrong. Not printed yet.
- **[Six-axis practice arm](examples/six-axis-practice-arm):** a servo arm modelled in code, with its script and motion checks. It is a study model, not for printing.

## In this repository

```text
skills/3d-modeling/     the skill: SKILL.md, guides and two calculators
src/robot_design_mcp/   the MCP server and its data
study/                  the study logs, what was left out, the lessons, and the merged rules
examples/               the sensor mount sketches, the pick-and-place arm test, the six-axis box arm and the practice arm
scripts/                rebuild the data and images, and check every number in this page
tests/                  run with: pip install -e ".[step,dev]" && pytest
```

## Credits

Thank you to the makers of all 1,431 designs and 200 tutorials. This repository holds notes and measurements about their work, never their CAD files or pictures. The robots on the cover are illustrations drawn for this page. Each design keeps its own licence, listed in [SOURCES.md](SOURCES.md). If one is yours and you want something corrected or removed, please open an issue.

Later additions come from the blog [Experiments in 3D](https://experimentsin3d.substack.com) by Paul Fremantle and the open tools described there. The standard hardware sizes are from [PD Warehouse](https://github.com/pzfreo/pd_warehouse) (Apache 2.0).

Made by [Dulaj Wickramanayake](https://github.com/Dulaj-04), with the study and code done by Claude. Code, skill and notes are under the [MIT licence](LICENSE).
