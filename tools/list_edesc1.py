import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
seen, out = set(), []
for e in o["enemies"]:
    t = (e["desc"] or "").strip()
    if t and t not in d and t not in seen:
        seen.add(t); out.append(t)
print("MISSING_DESC", len(out))
for i, t in enumerate(out[:70]):
    print(i, "|", t.replace(chr(10), " "))
