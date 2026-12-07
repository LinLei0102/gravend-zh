# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
keys = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kl, vl = len(k), len(v.strip())
    if (kl >= 60 and vl <= 14) or (kl <= 20 and vl >= 40) or (k.count("\n\n") >= 2 and v.count("\n\n") == 0):
        keys.append(k)
keys = list(dict.fromkeys(keys))
print("TOTAL", len(keys))
out = os.path.join(BASE, "data/audit")
rows = [{"i": i, "en": k} for i, k in enumerate(keys)]
half = (len(rows) + 1) // 2
for idx in range(2):
    part = rows[idx*half:(idx+1)*half]
    if part:
        json.dump(part, open(os.path.join(out, "in_fix%d.json" % idx), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print("fix%d" % idx, len(part))
