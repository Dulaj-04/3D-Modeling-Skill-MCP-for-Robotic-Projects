import json
from pathlib import Path

import pytest

from robot_design_mcp import library

ROOT = Path(__file__).resolve().parent.parent


def test_every_design_is_there_once():
    ds = library.designs()
    assert len(ds) == library.stats()["designs"] == 1431
    assert len({d["link"].lower().rstrip("/") for d in ds}) == 1431
    assert len({d["id"] for d in ds}) == 1431
    assert sum(d["files_opened"] for d in ds) == library.stats()["files_opened"] == 81523
    assert all(d["link"].startswith("https://") and d["licence"] and (d.get("lesson") or d.get("clever")) for d in ds)


def test_find_ranks_the_obvious_design_first():
    names = [d["name"] for d in library.find("cycloidal gearbox", limit=10)["designs"]]
    assert any("cycloid" in n.lower() for n in names[:3])


def test_find_filters():
    r = library.find("belt", kind="arms", open_licence_only=True, min_parts=10, limit=25)
    assert r["designs"]
    for d in r["designs"]:
        assert d["family"] == "Robot arms" and d["parts"] >= 10
        assert "none stated" not in d["licence"] and "NC" not in d["licence"]


def test_find_nothing_is_empty_not_an_error():
    assert library.find("zzzqqq")["designs"] == []


def test_bad_kind_and_source_say_what_is_allowed():
    with pytest.raises(ValueError, match="Robot arms"):
        library.find("belt", kind="toaster")
    with pytest.raises(ValueError, match="GitHub"):
        library.find("belt", source="printables")


@pytest.mark.parametrize("kind,family", [("hexapod", "Walking robots"), ("arms", "Robot arms"),
                                         ("drones", "Drones"), ("gripper", "Grippers and hands"),
                                         ("Robot arms", "Robot arms"), ("exoskeletons", "Prosthetics and exoskeletons")])
def test_kinds(kind, family):
    assert library.match_family(kind) == family


def test_get_by_id_name_and_link():
    d = library.designs()[10]
    assert library.get(d["id"]) == library.get(d["link"])
    assert d.items() <= library.get(d["id"]).items()
    with pytest.raises(ValueError, match="Close ones"):
        library.get("thor arm that does not exist")


def test_typical_sizes():
    w = library.typical_wall()
    assert w["lower_quarter"] <= w["typical"] <= w["upper_quarter"]
    h = library.typical_holes("M3 x 10")
    assert h["standard"]["medium"] == 3.4
    assert {x["hole_mm"] for x in h["seen"]} >= {3.2, 3.4}
    p = library.typical_part_size("drones")
    assert p["fits_180_mm_printer"] <= p["fits_256_mm_printer"] <= p["designs"]
    with pytest.raises(ValueError):
        library.typical_holes("banana")


def test_rules():
    r = library.rules_about("gripper")
    assert r["rules"] and all(x["rule"] for x in r["rules"])
    with pytest.raises(ValueError):
        library.rules_about("  ")


@pytest.mark.parametrize("part,kind,rule,feature,case", [
    ("bracket for an MG90S servo at the elbow of a small arm", "arm or joint", "Hold both ends", "Cable", "Power off"),
    ("enclosure for an ESP32 board with a battery", "enclosure", "Lids", "Snap", "Plug wider"),
    ("mount for an ultrasonic sensor on the front of my robot", "sensor mount", "Invisible volumes", "Sensor", "Knocked"),
    ("gripper for a 50 mm box", "gripper", "Support the jaws", "Hard stop", "Closes on nothing"),
    ("wheel hub for a TT motor", "wheel, gear or hub", "Check the hub first", "Set screw", "Reverses"),
])
def test_brief_fits_the_part(part, kind, rule, feature, case):
    b = library.brief(part)
    assert kind in b["kinds"]
    assert rule in [r["name"] for r in b["rules"]]
    assert feature in [p["feature"] for p in b["placement"]]
    assert any(case in c for c in b["cases_users_forget"])
    assert b["mistakes"] and b["designs"] and b["order_of_work"]
    assert len(json.dumps(b)) < 20000


def test_brief_for_something_unknown_still_helps():
    b = library.brief("zzzqqq")
    assert b["kinds"] == [] and b["cases_users_forget"] and b["order_of_work"]


def test_mistakes_placement_and_tutorials():
    s = library.stats()
    assert len(library.mistakes_about()["mistakes"]) == s["mistakes"]
    assert len(library.placement_of()["placement"]) == s["placements"]
    assert library.placement_of("rib")["placement"][0]["feature"] == "Rib"
    assert "snap" in json.dumps(library.tutorials_about("snap fit")["tutorials"][0]).lower()
    assert library.tutorials_about("snap fit")["tutorials"][0]["link"].startswith("https://")


def test_answers_ask_to_keep_sources_in_the_background():
    for r in (library.brief("gripper"), library.find("gripper"), library.rules_about("gripper"),
              library.mistakes_about(), library.placement_of(), library.tutorials_about("gripper")):
        assert "Do not list designs" in r["note"]


def test_our_reading_is_never_passed_off_as_the_teams_words():
    for d in library.designs():
        assert not d.get("team_says") or d["source"] == "Competitions"
        assert "why_it_may_have_done_well" not in d


def test_data_matches_the_logs():
    """The shipped files are what build_data.py makes from study/."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("build_data", ROOT / "scripts" / "build_data.py")
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    holes = b.all_github_holes()
    fresh = [b.make(n, r, holes) for n in ("github", "model-sites", "competitions") for r in b.rows(n)]
    shipped = [{k: v for k, v in d.items() if k != "id"} for d in library.designs()]
    assert json.loads(json.dumps(fresh)) == shipped
