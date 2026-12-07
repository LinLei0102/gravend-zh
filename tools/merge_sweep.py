# -*- coding: utf-8 -*-
import json, os, re, collections
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
upd = 0
for i in range(6):
    rows = json.load(open(os.path.join(BASE, "data/audit/out_sw%d.json" % i), encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if en and zh and d.get(en) != zh:
            d[en] = zh; upd += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("UPDATED", upd, "TOTAL", len(d))
for probe in ["梦丘", "梦之丘", "真·", "真狼", "被寻回者", "寻回者"]:
    c = sum(1 for v in d.values() if isinstance(v, str) and probe in v)
    print("VARIANT", probe, c)
