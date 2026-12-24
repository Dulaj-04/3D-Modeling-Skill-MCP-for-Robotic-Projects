import pytest

from robot_design_mcp import measure, parts

trimesh = pytest.importorskip("trimesh")


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("ROBOT_DESIGN_HOME", str(tmp_path / "home"))


def test_plate_with_known_sizes(tmp_path):
    """A 40 x 30 x 4 mm ring-shaped plate built from numbers we know."""
    m = trimesh.creation.annulus(r_min=1.7, r_max=15, height=4, sections=96)
    f = tmp_path / "ring.stl"
    m.export(f)
    r = measure.study(str(f))
    assert r["overall_mm"] == pytest.approx([30, 30, 4], abs=0.1)
    assert r["bodies"] == 1
    assert r["parts"][0]["wall_mm"]["typical"] == pytest.approx(4, abs=0.05)
    assert r["holes_mm"] == [dict(diameter=3.4, count=2)]
    assert r["volume_cm3"] == pytest.approx(3.14159 * (15**2 - 1.7**2) * 4 / 1000, rel=0.01)


def test_two_bodies(tmp_path):
    a, b = trimesh.creation.box((10, 10, 10)), trimesh.creation.box((5, 5, 5))
    b.apply_translation((20, 0, 0))
    f = tmp_path / "two.stl"
    trimesh.util.concatenate([a, b]).export(f)
    r = measure.study(str(f))
    assert r["bodies"] == 2 and r["parts"][0]["size_mm"] == [10, 10, 10] and not r["holes_mm"]


def test_step_file_with_known_volume(tmp_path):
    pytest.importorskip("OCP")
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer

    writer = STEPControl_Writer()
    writer.Transfer(BRepPrimAPI_MakeBox(40.0, 30.0, 4.0).Shape(), STEPControl_AsIs)
    f = tmp_path / "plate.step"
    writer.Write(str(f))
    r = measure.study(str(f))
    assert r["volume_cm3"] == pytest.approx(4.8, abs=0.001)
    assert r["bodies"] == 1


def test_bad_files(tmp_path):
    with pytest.raises(ValueError, match="No file"):
        measure.study(str(tmp_path / "none.stl"))
    with pytest.raises(ValueError, match="Cannot measure"):
        measure.study("/etc/passwd")


def test_parts_round_trip():
    assert parts.listed()["count"] == 0
    parts.save("servo", "Tower Pro MG90S", {"body length": 22.8}, "datasheet", confirmed_by_user=False)
    assert "NOT confirmed" in parts.listed("mg90")["parts"]["servo"]["status"]
    r = parts.save("servo", "Tower Pro MG90S", {"body length": 22.6}, "calipers", confirmed_by_user=True)
    assert r["replaced"]["sizes_mm"] == {"body length": 22.8}
    assert parts.listed()["parts"]["servo"]["status"] == "confirmed"


def test_parts_refuse_bad_input_and_never_overwrite_a_damaged_file():
    with pytest.raises(ValueError):
        parts.save("x", "y", {"a": 0}, "calipers", True)
    parts.store().parent.mkdir(parents=True)
    parts.store().write_text("{broken")
    with pytest.raises(ValueError, match="damaged"):
        parts.save("x", "y", {"a": 1}, "calipers", True)
    assert parts.store().read_text() == "{broken"
