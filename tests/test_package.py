import json
from importlib.metadata import entry_points

from ovos_teacher_data_food_gb import DATA


def test_entry_point():
    names = [ep.name for ep in entry_points(group="ovos.teacher.data")]
    assert "food-gb" in names


def test_meta():
    for key in ("license", "credit", "source", "langs", "country", "name"):
        assert DATA[key], key


def test_food():
    if not DATA["ready"]:
        return  # no data yet (waiting for the licence)
    with open(DATA["file"], encoding="utf-8") as f:
        data = json.load(f)
    assert data["license"] == DATA["license"]
    assert len(data["foods"]) >= 30
    for food, v in data["foods"].items():
        assert v["code"], food
        assert v["per_100g"].get("energy_kcal") is not None, food
        assert all(n in data["units"] for n in v["per_100g"]), food
