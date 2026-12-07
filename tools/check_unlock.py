import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k in ["Unlock","Unlock · 1 AP","MATERIAL","Material","WEAPON","Weapon","ALL","All"]:
    print(repr(k), "->", repr(d.get(k)))
