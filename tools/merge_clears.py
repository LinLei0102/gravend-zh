# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
rows = json.load(open(os.path.join(BASE, "data/audit/out_clear0.json"), encoding="utf-8"))
upd, add = 0, 0
for r in rows:
    en, zh = r.get("en", ""), (r.get("zh") or "").strip()
    if not en or not zh: continue
    if en in d:
        if d[en] != zh: upd += 1
        d[en] = zh
    else:
        d[en] = zh; add += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("UPDATED", upd, "ADDED", add, "TOTAL", len(d))
