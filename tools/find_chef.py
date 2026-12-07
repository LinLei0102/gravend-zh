import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    s = str(v)
    if "厨师配" in s or "Chef" in k or "Recipe" in k:
        print(repr(k)[:60], "->", repr(v)[:40])
