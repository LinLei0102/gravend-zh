# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
rows = json.load(open(os.path.join(BASE, "data/audit/missing_options.json"), encoding="utf-8"))
out = os.path.join(BASE, "data/audit")
N = 4
size = (len(rows) + N - 1) // N
for c in range(N):
    part = rows[c*size:(c+1)*size]
    if part:
        json.dump([{"en": s} for s in part], open(os.path.join(out, "in_miss%d.json" % c), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print("miss", c, len(part))
