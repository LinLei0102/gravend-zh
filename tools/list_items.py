import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
mi = [e for e in o["items"] if e["name"] not in d]
mo = [e for e in o["others"] if e["name"] not in d]
print("ITEMS_TOTAL", len(o["items"]), "MISSING", len(mi))
print("OTHERS_TOTAL", len(o["others"]), "MISSING", len(mo))
for i, e in enumerate(mi[:60]): print(i, e["name"])
