import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
left = []
for e in o["enemies"]:
    if e["name"] not in d and e["name"] not in left:
        left.append(e["name"])
print("UNIQUE_LEFT", len(left))
for i, n in enumerate(left): print(i, n)
