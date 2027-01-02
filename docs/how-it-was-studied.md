# How the designs were studied

Studied on 23 and 24 December 2026 by Claude, at Dulaj Wickramanayake's request.

## What counts as one design

- Its files were really opened. A link, a star count or a description does not count.
- It has several parts of its own. Simple shapes, single brackets, toys and copies were left out. The early GitHub rounds asked for at least 8 own parts. The last round also took complete small robots with about 4 or more.
- It is about robotics, including drones, RC vehicles, prosthetics, exoskeletons, and single joints or gearboxes.
- Its CAD was made by people. Projects whose history or text shows CAD made by an AI model were left out, 81 of them on GitHub. Only AI use that the maker shows can be found this way, so one may have slipped through.
- It is counted once. No link appears twice across the three logs.

923 more designs were looked at and left out: 385 from GitHub, 345 from model sites and 193 from competitions. The reasons are in the `study/*-rejected.csv` files.

## What was done with each one

1. Every design file that could be read was opened, to measure outer size, holes and, for part of the designs, walls.
2. Where the files hold an assembled robot, it was put together, pulled apart and cut open, and looked at in each state. Where they hold only parts, those were looked at one by one, whole and cut open.
3. Notes were written on structure, joints, drive and assembly, on what is clever and why, with one lesson per design.
4. For competition robots, the result was searched for outside the team's own page.

| How deep | GitHub | Model sites | Competitions | Total |
|---|---:|---:|---:|---:|
| Whole design seen together, pulled apart and cut open | 405 | 297 | 173 | 875 |
| One main module that way | 84 | 0 | 14 | 98 |
| Part by part, no assembled design in the files | 177 | 201 | 60 | 438 |
| Outside only: simplified official models or preview pictures | 0 | 20 | 0 | 20 |

By size of the machine, 329 designs are simple, 516 medium and 586 complex.

## The tutorials

200 video tutorials from 123 channels were studied for how makers order their work and why. 107 more were looked at and left out, mostly because they only teach which button to press. 191 were studied by their full transcript, and for 70 of those 20 still frames were looked at too. The 9 silent ones were studied by 20 still frames each. The picture of the other 121 was not looked at. How each one was studied is in the `how_studied` column of `study/youtube.csv`. Numbers in them are the maker's own claims, for their own printer and material.

## From notes to rules

The four sets of lessons said many things more than once. They were merged into 103 rules in 11 topics, in `study/knowledge/`, counting one rule added later (see below). The same folder holds the mistakes, the reasons for placing each feature, the reasons for common shapes, and the cases people forget to mention. The example designs named with a rule were checked against the logs.

## Added on 2 January 2027

One rule, four mistakes, the tables of standard screw, insert and bearing sizes, and several checks in the skill come from other reading: the twelve posts of the blog [Experiments in 3D](https://experimentsin3d.substack.com) by Paul Fremantle, and the code and documents of [PD Warehouse](https://github.com/pzfreo/pd_warehouse), [build123d-mcp](https://github.com/pzfreo/build123d-mcp), [PartUp](https://github.com/pzfreo/partup) and [augura](https://github.com/pzfreo/augura). They are not part of the designs and tutorials counted above.

The posts were read as text, without their pictures. The tools were not run. The insert table was also compared with the makers' own pages, and two of the five bearings with SKF. The other hardware sizes come from PD Warehouse alone, so check any size that decides a fit.

## Limits

- Nothing was printed, built or strength tested. The rules are common practice, not proof.
- What a shape is for is a reading of the shape, unless a note says "team says" or a tutorial's maker says it.
- Not every file opened. On GitHub 39,760 of 45,227 design files were opened, and 3,258 of the rest are exact copies of an opened file. In the competition projects it was 29,266 of 31,401. Most of the others are SolidWorks files saved without a readable shape, or game field and electronics libraries.
- Inventor, Fusion and other files that need the maker's own program were not opened, and are not in those totals.
- In very large designs the smallest parts were measured by script and not looked at.
- Wall thickness was measured in 625 designs and hole sizes in 1,174. For competition designs, the log holds the eight commonest hole sizes. Sketchfab models state no true scale, so no sizes were taken from them.
- A hole size does not say what the hole is for.
- 84 competition results are confirmed by an outside source, and for 134 designs no result was found. A good result does not prove that one detail won it.
- Part counts are approximate, because bought parts were filtered by name and shape.
- The kinds in the charts are grouped from about 200 category words, so they differ a little from the groups in the lessons files.

## Respecting the makers

- No CAD file or picture of anyone else's design is in this repository.
- Designs marked "No AI" were left out. One, TAKTO-one, was opened before its terms were noticed, and then removed.
- 524 designs state no licence. They were looked at, and must not be copied without asking.
- Thingiverse, Printables and GrabCAD were not scraped. The Thingiverse designs come from the Thingi10K research set, and the Sketchfab ones from Objaverse.

## Rebuild it

```
python scripts/build_data.py      # study/ to the server's data and SOURCES.md
python scripts/make_images.py     # charts and diagrams, needs Chrome
python scripts/check_numbers.py   # every number in the README and this page
```
