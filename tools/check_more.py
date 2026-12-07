import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
for k in ["Selected:", "Selected", "MP", "Damage: {n}", "Damage:", "Formula: {x}", "Formula:",
          "Spell damage bypasses enemy DEF.", "Spell damage bypasses enemy {x}."]:
    print(repr(k), "->", repr(d.get(k)))
