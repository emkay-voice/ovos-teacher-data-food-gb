"""Shared by every food data package's build tool: the nutrients the Cooking
Teacher knows, in the units it says them in, and how food.json is written."""
import json
from pathlib import Path

UNITS = {"energy_kcal": "kcal", "energy_kj": "kJ", "protein": "g", "fat": "g", "carbohydrate": "g", "fibre": "g", "sugar": "g", "vitamin_c": "mg", "vitamin_a": "µg", "vitamin_d": "µg", "vitamin_b12": "µg", "folate": "µg", "calcium": "mg", "iron": "mg", "potassium": "mg", "sodium": "mg", "magnesium": "mg", "zinc": "mg"}
SCALE = {("g", "mg"): 1000, ("mg", "g"): 0.001, ("mg", "µg"): 1000, ("µg", "mg"): 0.001,
         ("g", "µg"): 1e6, ("kj", "kcal"): 1 / 4.184, ("kcal", "kj"): 4.184}


def convert(value, unit, nutrient):
    """value in unit -> the teacher's unit for nutrient (None stays None)."""
    if value is None:
        return None
    want = UNITS[nutrient]
    unit = (unit or want).replace("RE/", "").replace("RAE", "µg").replace("mcg", "µg").replace("ug", "µg")
    if unit.lower() == want.lower():
        return round(float(value), 2)
    return round(float(value) * SCALE[(unit.lower(), want.lower())], 2)


def write(path, meta, foods):
    out = dict(meta, per="100 g", units=UNITS, foods=foods)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=False)
        f.write("\n")
    missing = sorted(n for n in UNITS for v in foods.values() if v["per_100g"].get(n) is None)
    print(f"{len(foods)} foods -> {path}")
    if missing:
        print("not given by the source (the teacher falls back for these):", sorted(set(missing)))
