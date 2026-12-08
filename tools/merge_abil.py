# -*- coding: utf-8 -*-
import json, io, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(io.open(p, encoding="utf-8"))
added = 0
for f in ["abil_1.json", "abil_2.json", "abil_3.json", "abil_4.json", "abil_5.json"]:
    part = json.load(io.open(os.path.join(BASE, "data/audit", f), encoding="utf-8"))
    for k, v in part.items():
        d[k] = v
        added += 1
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
desc = json.load(io.open(os.path.join(BASE, "data/audit/ability_descs.json"), encoding="utf-8"))
miss = [x for x in desc if x not in d]
print("ADDED", added, "TOTAL", len(d), "MISSING", len(miss))
io.open(os.path.join(BASE, "data/audit/abil_missing.json"), "w", encoding="utf-8").write(json.dumps(miss, ensure_ascii=False, indent=1))
for m in miss: print("  -", m[:120])
