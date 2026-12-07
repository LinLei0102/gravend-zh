# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added, empty = 0, 0
for i in range(8):
    rows = json.load(open(os.path.join(BASE, "data/audit/out_big%d.json" % i), encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if not en: continue
        if not zh: empty += 1; continue
        if en not in d: added += 1
        d[en] = zh
REP = [("银之城", "白银之城"), ("银城", "白银之城"), ("永墓", "永寂归所"), ("质疑之神", "受质疑之神")]
n = 0
for k, v in d.items():
    if not isinstance(v, str): continue
    nv = v
    for a, b in REP: nv = nv.replace(a, b)
    nv = re.sub(r"琳(?!恩)", "琳恩", nv)
    if nv != v:
        d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "EMPTY", empty, "NORMALIZED", n, "TOTAL", len(d))
