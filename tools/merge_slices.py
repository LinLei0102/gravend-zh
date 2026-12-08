# -*- coding: utf-8 -*-
import json, io, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(io.open(p, encoding="utf-8"))
added = skipped = 0
for tag in "ABCD":
    part = json.load(io.open(os.path.join(BASE, "data/audit/tl_%s.json" % tag), encoding="utf-8"))
    for k, v in part.items():
        if not v or v.strip() == k.strip():
            skipped += 1
            continue
        d[k] = v
        added += 1
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "SKIPPED_IDENTICAL", skipped, "TOTAL", len(d))
