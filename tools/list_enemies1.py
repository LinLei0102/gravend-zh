import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
miss = [e for e in o["enemies"] if e["name"] not in d]
print("TOTAL", len(miss))
for i, e in enumerate(miss[:135]):
    print(i, "|", e["name"], "|", (e["desc"] or "")[:80].replace(chr(10), " "))
