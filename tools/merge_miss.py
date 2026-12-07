# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added = 0
for i in range(4):
    rows = json.load(open(os.path.join(BASE, "data/audit/out_miss%d.json" % i), encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if en and zh:
            if en not in d: added += 1
            d[en] = zh
REP = [("真实的", "真"), ("钓鱼人", "垂钓者"), ("瑞恩", "琳恩"), ("躯体匠", "躯体铁匠")]
n = 0
for k, v in d.items():
    if not isinstance(v, str): continue
    nv = v
    for a, b in REP: nv = nv.replace(a, b)
    if nv != v:
        d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "NORMALIZED", n, "TOTAL", len(d))
