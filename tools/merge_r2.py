# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added = 0
for r in json.load(open(os.path.join(BASE, "data/audit/out_r2.json"), encoding="utf-8")):
    en, zh = r.get("en",""), (r.get("zh") or "").strip()
    if en and zh:
        if en not in d: added += 1
        d[en] = zh
REP = [("科恩","克恩"), ("凯姆","克姆"), ("阿米","艾米"), ("林恩","琳恩")]
n = 0
for k, v in d.items():
    if not isinstance(v, str): continue
    nv = v
    for a, b in REP: nv = nv.replace(a, b)
    if nv != v: d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "NORM", n, "TOTAL", len(d))
