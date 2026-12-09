"""McCance and Widdowson's (United Kingdom): what is in the food, per 100 g, for the
Cooking Teacher. The data has its own licence – see LICENSE-NOTES.md."""
import json
from os.path import dirname, exists, join

_HERE = join(dirname(__file__), "data")
with open(join(dirname(__file__), "meta.json"), encoding="utf-8") as _f:
    META = json.load(_f)

#: read by ovos_teacher_core.data (entry point group "ovos.teacher.data")
DATA = {"path": _HERE, "file": join(_HERE, "food.json"), "kind": "food",
        "ready": exists(join(_HERE, "food.json")), **META}
