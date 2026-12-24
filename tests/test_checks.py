from robot_design_mcp.checks import Sheet, check


def results(**k):
    return {c["check"]: c["result"] for c in check(Sheet(**k))["checks"]}


def test_unknown_and_unconfirmed_sizes_fail():
    r = results(sizes=[dict(name="board", source="needs_measuring"),
                       dict(name="servo", mm=22.8, source="datasheet", bought_part=True),
                       dict(name="servo ok", mm=22.8, source="datasheet_confirmed", bought_part=True),
                       dict(name="rib", mm=3, source="suggested")])
    assert r == {"size 'board'": "fail", "size 'servo'": "fail", "size 'servo ok'": "pass", "size 'rib'": "warn"}


def test_holes():
    r = results(holes=[dict(name="tight", diameter_mm=3.0, screw="M3", plastic_around_mm=1.2),
                       dict(name="fine", diameter_mm=3.2, screw="M3"),
                       dict(name="free", diameter_mm=3.4, screw="m3", plastic_around_mm=1.0),
                       dict(name="insert", diameter_mm=4.0, screw="M3", use="heat_insert", plastic_around_mm=1.2)])
    assert r["hole 'tight'"] == "fail" and r["plastic around 'tight'"] == "pass"
    assert r["hole 'fine'"] == "warn" and r["plastic around 'fine'"] == "not checked"
    assert r["hole 'free'"] == "pass" and r["plastic around 'free'"] == "fail"
    assert r["hole 'insert'"] == "pass" and r["plastic around 'insert'"] == "fail"


def test_screw_length():
    # 3 mm foot + 5 mm chassis + 2.4 mm nut + 1 mm of thread = 11.4 mm
    r = check(Sheet(screws=[dict(name="foot", screw="M3", length_mm=10, clamped_mm=8)]))
    assert r["checks"][0]["result"] == "fail" and "M3 x 12" in r["checks"][0]["why"]
    assert results(screws=[dict(name="foot", screw="M3", length_mm=12, clamped_mm=8)]) == {
        "screw 'foot'": "not checked"}
    assert results(screws=[dict(name="foot", screw="M3", length_mm=12, clamped_mm=8, room_beyond_mm=6)]) == {
        "screw 'foot'": "pass"}
    assert results(screws=[dict(name="foot", screw="M3", length_mm=12, clamped_mm=8, room_beyond_mm=3)]) == {
        "screw 'foot'": "fail"}


def test_walls_gaps_joints():
    r = results(walls=[dict(name="skin", mm=0.6), dict(name="arm", mm=2.4, carries_load=True)],
                gaps=[dict(name="pin", per_side_mm=0.1, fit="moving"), dict(name="lid", per_side_mm=0.6, fit="removable")],
                joints=[dict(name="elbow", supported_both_sides=False)])
    assert r["wall 'skin'"] == "fail" and r["wall 'arm'"] == "pass"
    assert r["gap 'pin'"] == "fail" and r["gap 'lid'"] == "warn"
    assert r["joint 'elbow': held on both sides"] == "warn" and r["joint 'elbow': end stop"] == "not checked"


def test_envelope_and_bed():
    r = results(outer_mm=(200, 100, 50), limit_mm=(250, 90, 60), bed_mm=(180, 220, 200))
    assert r == {"space limit": "fail", "printer bed": "pass"}


def test_empty_sheet_is_not_a_pass():
    assert "nothing was checked" in check(Sheet())["verdict"]


def test_not_checked_never_reads_as_done():
    v = check(Sheet(holes=[dict(name="a", diameter_mm=3.4, screw="M3")]))["verdict"]
    assert "could not be checked" in v
