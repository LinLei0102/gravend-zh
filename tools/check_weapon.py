import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
for k in ["Weapon", "Weapon.", "Weapons", "Shield", "Shield.", "Head", "Acc", "Body"]:
    print(k, "->", d.get(k))
