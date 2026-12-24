"""Starts the real server as a separate process and talks to it over stdio."""
import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def talk():
    params = StdioServerParameters(command=sys.executable, args=["-m", "robot_design_mcp"])
    async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        out = dict(tools=await s.list_tools(), prompts=await s.list_prompts(), resources=await s.list_resources())
        out["find"] = await s.call_tool("find_design", dict(query="belt driven elbow", kind="arm", limit=2))
        out["brief"] = await s.call_tool("design_brief", dict(part="gripper for a 50 mm box"))
        out["check"] = await s.call_tool("check_sheet", dict(sheet=dict(
            holes=[dict(name="foot", diameter_mm=3.0, screw="M3", plastic_around_mm=2)])))
        out["bad"] = await s.call_tool("typical_size", dict(what="holes", screw="M99"))
        out["prompt"] = await s.get_prompt("design_a_part", dict(part="a servo bracket"))
        return out


def test_over_stdio():
    o = asyncio.run(asyncio.wait_for(talk(), 60))
    assert {t.name for t in o["tools"].tools} == {"design_brief", "where_to_put", "known_mistakes", "tutorials",
                                                  "find_design", "get_design", "typical_size", "design_rules",
                                                  "check_sheet", "study_file", "my_parts", "save_part"}
    assert all(t.description for t in o["tools"].tools)
    assert len(o["resources"].resources) == 2 and len(o["prompts"].prompts) == 1
    assert len(json.loads(o["find"].content[0].text)["designs"]) == 2
    assert json.loads(o["brief"].content[0].text)["rules"]
    assert json.loads(o["check"].content[0].text)["count"]["fail"] == 1
    assert "M99" in o["bad"].content[0].text
    assert "a servo bracket" in o["prompt"].messages[0].content.text
