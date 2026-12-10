"""Build food.json from CoFID 2021 (Open Government Licence v3.0).

    curl -Lo cofid.xlsx "https://assets.publishing.service.gov.uk/media/60538b91e90e07527df82ae4/McCance_Widdowsons_Composition_of_Foods_Integrated_Dataset_2021..xlsx"
    pip install openpyxl
    python tools/build.py cofid.xlsx

Each food the teacher knows is one chosen CoFID food code.
"""
import json
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).parent))
from common import convert, write  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_gb" / "data" / "food.json"

FOODS = {
    "carrot": "13-496", "broccoli": "13-502", "cucumber": "13-523", "lettuce": "13-520", "onion": "13-499",
    "pepper": "13-524", "banana": "14-318", "orange": "14-327", "strawberry": "14-324", "pear": "14-365",
    "bread": "11-1145", "rice": "11-862", "pasta": "11-450", "oats": "11-788", "potato": "13-490",
    "chicken": "18-323", "fish": "16-373", "egg": "12-937", "beans": "13-659", "lentils": "13-658",
    "milk": "12-313", "cheese": "12-346", "yoghurt": "12-184", "butter": "17-685", "oil": "17-038",
    "sweets": "17-101", "cake": "11-956", "fizzy_drink": "17-175", "salmon": "16-359", "beef": "18-470",
    "nuts": "14-896", "peas": "13-536", "spinach": "13-572", "kiwi": "14-371", "blueberries": "14-325",
    "avocado": "14-386", "chocolate": "17-491", "milk_chocolate": "17-648", "orange_juice": "14-329", "honey": "17-050",
    "liver_paste": "19-317", "peanut_butter": "14-892",
}
#: sheet -> {CoFID column code: (the teacher's nutrient, CoFID unit)}
SHEETS = {
    "1.3 Proximates": {"KCALS": ("energy_kcal", "kcal"), "KJ": ("energy_kj", "kJ"), "PROT": ("protein", "g"),
                       "FAT": ("fat", "g"), "CHO": ("carbohydrate", "g"), "AOACFIB": ("fibre", "g"),
                       "TOTSUG": ("sugar", "g")},
    "1.4 Inorganics": {"NA": ("sodium", "mg"), "K": ("potassium", "mg"), "CA": ("calcium", "mg"),
                       "MG": ("magnesium", "mg"), "FE": ("iron", "mg"), "ZN": ("zinc", "mg")},
    "1.5 Vitamins": {"RETEQU": ("vitamin_a", "µg"), "VITD": ("vitamin_d", "µg"), "VITB12": ("vitamin_b12", "µg"),
                     "FOLT": ("folate", "µg"), "VITC": ("vitamin_c", "mg")},
}


def number(v):
    if v is None or v == "N" or v == "":
        return None
    if isinstance(v, str):
        v = v.strip()
        if v in ("Tr", "tr", "0", ""):
            return 0.0
        try:
            return float(v)
        except ValueError:
            return None
    return float(v)


def main(xlsx):
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    codes = {c: food for food, c in FOODS.items()}
    foods = {food: {"code": c, "name": "", "per_100g": {}} for food, c in FOODS.items()}
    for sheet, wanted in SHEETS.items():
        rows = list(wb[sheet].iter_rows(values_only=True))
        head = rows[1]
        cols = {head.index(code): spec for code, spec in wanted.items()}
        for r in rows[3:]:
            food = codes.get(str(r[0]).strip()) if r and r[0] else None
            if not food:
                continue
            foods[food]["name"] = foods[food]["name"] or str(r[1]).strip()
            for i, (nutrient, unit) in cols.items():
                v = number(r[i])
                if v is not None:
                    foods[food]["per_100g"][nutrient] = convert(v, unit, nutrient)
    missing = [f for f, v in foods.items() if not v["per_100g"]]
    if missing:
        raise SystemExit(f"not found in CoFID: {missing}")
    write(OUT, META, foods)


META = json.loads(Path(__file__).with_name("meta.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    main(sys.argv[1])
