# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added = 0
for i in range(8):
    rows = json.load(open(os.path.join(BASE, "data/audit/out_b2_%d.json" % i), encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if en and zh:
            if en not in d: added += 1
            d[en] = zh
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("LATE_ADDED", added, "TOTAL", len(d))
