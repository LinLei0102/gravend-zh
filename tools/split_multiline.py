# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added, multi = 0, 0
for k, v in list(d.items()):
    if "\\n" not in k: continue
    multi += 1
    parts_en = [x.strip() for x in k.split("\\n")]
    parts_zh = [x.strip() for x in str(v).replace("\\n", "\n").split("\n")]
    if len(parts_en) != len(parts_zh):
        parts_zh = [x.strip() for x in str(v).split("\\n")]
    if len(parts_en) != len(parts_zh): continue
    for en, zh in zip(parts_en, parts_zh):
        if en and zh and en not in d:
            d[en] = zh; added += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
lines = json.load(open(os.path.join(BASE,"data/dungeon_lines.json"), encoding="utf-8"))
left = sum(1 for v in lines if v not in d)
print("MULTI_KEYS", multi, "LINE_ENTRIES_ADDED", added, "DUNGEON_LEFT", left, "TOTAL", len(d))
