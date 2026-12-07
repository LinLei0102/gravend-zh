import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
seen, out = set(), []
for e in o["items"]:
    t = (e["desc"] or "").strip()
    if t and t not in d and t not in seen and not re.search(r'[\u4e00-\u9fff]', t):
        seen.add(t); out.append(t)
print("MISSING_ITEM_DESC", len(out))
for i, t in enumerate(out[:40]):
    print(i, "|", t[:110])
