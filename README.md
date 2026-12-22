# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-food-gb/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> ovos-teacher-data-food-gb

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **McCance and Widdowson's** (United Kingdom), packed
as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher).


The data is not ours. It keeps its own licence (Open Government Licence v3.0), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Contains public sector information licensed under the Open Government Licence v3.0: McCance and Widdowson's Composition of Foods Integrated Dataset (CoFID) 2021.

Source: McCance and Widdowson's The Composition of Foods Integrated Dataset (CoFID) 2021, Public Health England / Office for Health Improvement and Disparities – <https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-gb = "ovos_teacher_data_food_gb:DATA"
```

`ovos_teacher_core.data.get("food-gb")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (en). The Cooking Teacher picks
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_gb/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_gb/data/` is Open Government Licence v3.0.
