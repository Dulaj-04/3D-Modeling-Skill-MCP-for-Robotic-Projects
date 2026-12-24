"""The MCP server: its tools, one prompt, and the study's lessons as resources."""

from __future__ import annotations

import functools
import sys
from typing import Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

from . import __version__, checks, library, measure, parts

N = f"{library.stats()['designs']:,}"
VIDEOS = library.stats()["videos"]["studied"]
INSTRUCTIONS = f"""\
Knowledge from {N} studied robotics designs and {VIDEOS} modelling tutorials, for designing robot parts. It does not
draw: use a CAD tool for that.

For a new part, call design_brief first. It gives the rules, placement reasons, real failures, forgotten cases and
similar designs for that part. Go deeper with find_design, where_to_put, known_mistakes and tutorials.
Ask the user what the part is for and exactly which bought parts it holds, and look in my_parts. Agree every size, run
check_sheet, show a sketch, and build in 3D only after they approve.

Use the knowledge in the background, like experience. Say why a thing sits where it does and warn about risks without
being asked, but do not list which design or video it came from unless the user asks. Say "studied", never "trained on".
Nothing in the study was printed or strength tested, so call its numbers common practice, not proof."""

mcp = MCPServer("robot-design", title="3D Modeling Skill & MCP for Robotic Projects", version=__version__, instructions=INSTRUCTIONS)
READ = ToolAnnotations(readOnlyHint=True, openWorldHint=False)


def tool(annotations: ToolAnnotations):
    """Register a tool. Our own messages reach the assistant; the SDK hides the text of any other error."""
    def wrap(fn):
        @functools.wraps(fn)
        def run(*args, **kwargs):
            try:
                return fn(*args, **kwargs)
            except (ValueError, RuntimeError, OSError) as e:
                raise ToolError(str(e)) from e
        return mcp.tool(annotations=annotations)(run)
    return wrap


@tool(READ)
def design_brief(part: str) -> dict:
    """Start here for any new part. What an experienced designer would already have in mind for it.

    Returns the rules that apply, where features go and why, mistakes others made, cases users forget to mention, and
    similar designs with what is clever about them.
    part: the job in plain words, such as "bracket for an MG90S servo at the elbow of a small arm".
    """
    return library.brief(part)


@tool(READ)
def find_design(query: str, kind: str = "", source: str = "", open_licence_only: bool = False, min_parts: int = 0,
                limit: int = 5) -> dict:
    """Search the studied robotics designs by what they do or how they are built. Says what is clever in each, and why.

    query: plain words, such as "belt driven elbow" or "tracked chassis with tension slot".
    kind: optional family or type, such as "Robot arms", "hexapod", "gripper", "drone".
    source: optional, "GitHub", "Model sites" or "Competitions".
    open_licence_only: leave out designs with no licence, a non-commercial one or an own licence text.
    """
    return library.find(query, kind, source, open_licence_only, min_parts, limit)


@tool(READ)
def get_design(design: str) -> dict:
    """Everything the study noted about one design. Give the id, name or link from find_design."""
    return library.get(design)


@tool(READ)
def typical_size(what: Literal["wall", "holes", "largest_part"], kind: str = "", screw: str = "M3") -> dict:
    """What real robot designs use: wall thickness, screw holes, or the size of the largest part.

    kind: optional family, such as "Drones" or "Robot arms". screw: only for holes, M2 to M5.
    """
    if what == "wall":
        return library.typical_wall(kind)
    if what == "holes":
        return library.typical_holes(screw, kind)
    return library.typical_part_size(kind)


@tool(READ)
def design_rules(topic: str, limit: int = 8) -> dict:
    """Modelling rules from the study about a topic, merged from every source so nothing is said twice.

    topic: such as "gripper", "belt tension", "servo horn", "heat inserts", "splitting big parts".
    """
    return library.rules_about(topic, limit)


@tool(READ)
def where_to_put(feature: str = "") -> dict:
    """Where a feature belongs, why, and what goes wrong otherwise. Also why common shapes and curves look as they do.

    feature: such as "screws", "bearing", "rib", "cable", "sensor", "curved link". Empty gives the whole table.
    """
    return library.placement_of(feature)


@tool(READ)
def known_mistakes(topic: str = "") -> dict:
    """What failed in real builds, why, and what to do instead. Check a design against these before showing it.

    topic: such as "servo", "gearbox", "screw length", "chassis". Empty gives all of them.
    """
    return library.mistakes_about(topic)


@tool(READ)
def tutorials(topic: str, limit: int = 5) -> dict:
    """How experienced makers model something, with their reasons and numbers, from studied video tutorials.

    topic: such as "snap fit", "cycloidal gearbox", "servo bracket", "print orientation".
    """
    return library.tutorials_about(topic, limit)


@tool(READ)
def check_sheet(sheet: checks.Sheet) -> dict:
    """Check the agreed sizes of a part before drawing it in 3D.

    Finds sizes nobody measured, tight holes, thin walls, screws that are too short or hit the bottom, fits that bind,
    joints held on one side, and parts too big for the space or printer. All sizes in mm.
    """
    return checks.check(sheet)


@tool(READ)
def study_file(path: str) -> dict:
    """Measure a STEP, STL, 3MF, OBJ or PLY file: size, bodies, walls, holes, compared with the studied designs.

    path: a file on the computer this server runs on.
    """
    return measure.study(path)


@tool(READ)
def my_parts(search: str = "") -> dict:
    """The user's saved servos, boards, screws and other bought parts, with where each size came from."""
    return parts.listed(search)


@tool(ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=False))
def save_part(name: str, exact_type: str, sizes_mm: dict[str, float], source: str, confirmed_by_user: bool,
              checked_against_photo: bool = False, notes: str = "") -> dict:
    """Save a bought part so its sizes need not be asked again. Replaces a part with the same name.

    source: datasheet link or "measured with calipers".
    confirmed_by_user: true only if the user said these sizes are right for the part in their hand.
    """
    return parts.save(name, exact_type, sizes_mm, source, confirmed_by_user, checked_against_photo, notes)


@mcp.resource("study://numbers", mime_type="application/json")
def study_numbers() -> dict:
    """What was studied, in numbers."""
    return library.stats()


@mcp.resource("study://rules", mime_type="application/json")
def study_rules() -> list:
    """Every modelling rule from the study."""
    return library.rules()


@mcp.prompt()
def design_a_part(part: str) -> str:
    """Design a robot part step by step, asking before drawing."""
    return f"""I need: {part}

Work in this order.
1. Call design_brief for this part and use it in the background. Do not tell me which designs or videos it came from
   unless I ask.
2. Say what you already know. Then ask everything at once in one short numbered list, each with your suggested answer:
   what it holds, what it attaches to, the exact type of every bought part, the space limit, the loads, my printer and
   filament, and any case I seem to have forgotten.
3. Check my_parts for each bought part. If one is missing, find its official datasheet, show me the sizes and ask if
   they are right for mine. Save them with save_part once I confirm.
4. Show a simple line drawing and ask: "Is this what you mean?" Say where the main features go and why, and name the
   biggest risk.
5. List every size with your suggestion and its source. Run check_sheet and known_mistakes, and fix what fails.
6. Show a detailed sketch with every size on it. Build in 3D only after I say yes.
7. Export, measure the file with study_file, and compare it with the sketch, size by size."""


def main() -> None:
    if "--version" in sys.argv[1:]:
        print(f"robot-design-mcp {__version__}, {N} designs")
        return
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
