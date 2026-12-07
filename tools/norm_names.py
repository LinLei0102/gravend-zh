# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
REP = [("真·", "真"), ("梦之丘", "梦丘"), ("被寻回者", "寻回者")]
n = 0
for k, v in d.items():
    if not isinstance(v, str):
        continue
    nv = v
    for a, b in REP:
        nv = nv.replace(a, b)
    if nv != v:
        d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("NORMALIZED", n, "TOTAL", len(d))
