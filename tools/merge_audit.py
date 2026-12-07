# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added, updated, missing = 0, 0, 0
for n in ["dlg0", "dlg1", "ui0", "ui1"]:
    f = os.path.join(BASE, "data/audit/out_" + n + ".json")
    rows = json.load(open(f, encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if not en or not zh:
            missing += 1; continue
        if en in d:
            if d[en] != zh: updated += 1
            d[en] = zh
        else:
            d[en] = zh; added += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "UPDATED", updated, "EMPTY", missing, "TOTAL", len(d))
