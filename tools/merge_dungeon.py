# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
NORM = {"银城":"白银之城","蜃景":"幻景城","瑟什霍德":"门槛镇","迷雾镇":"迷雾","菌丝之民":"菌丝民","菌民":"菌丝民","琳恩":"琳"}
added, skipped, empty = 0, 0, 0
for k in range(8):
    f = os.path.join(BASE, f"data/dungeon/out_{k}.json")
    if not os.path.exists(f): continue
    rows = json.load(open(f, encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en",""), (r.get("zh") or "").strip()
        if not en: continue
        if not zh: empty += 1; continue
        for a, b in NORM.items(): zh = zh.replace(a, b)
        if en in d: skipped += 1; continue
        d[en] = zh; added += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
lines = json.load(open(os.path.join(BASE,"data/dungeon_lines.json"), encoding="utf-8"))
left = sum(1 for v in lines if v not in d)
print("ADDED", added, "SKIPPED", skipped, "EMPTY", empty, "DUNGEON_LEFT", left, "TOTAL", len(d))
