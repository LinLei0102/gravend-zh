# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added, empty = 0, 0
for i in [0,1,3,4,5,6,7]:
    f = os.path.join(BASE, "data/audit/out_r%d.json" % i)
    if not os.path.exists(f): continue
    for r in json.load(open(f, encoding="utf-8")):
        en, zh = r.get("en",""), (r.get("zh") or "").strip()
        if not en: continue
        if not zh: empty += 1; continue
        if en not in d: added += 1
        d[en] = zh
REP = [("银之城", "白银之城"), ("躯体锻匠", "躯体铁匠"), ("银城", "白银之城")]
n = 0
for k, v in d.items():
    if not isinstance(v, str): continue
    nv = v
    for a, b in REP: nv = nv.replace(a, b)
    if nv != v: d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "EMPTY", empty, "NORM", n, "TOTAL", len(d))
