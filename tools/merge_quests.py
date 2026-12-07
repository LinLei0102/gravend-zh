# -*- coding: utf-8 -*-
import json, io, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
added = 0
for f in ["qz_A.json", "qz_B.json", "qz_C.json"]:
    part = json.load(io.open(os.path.join(BASE, "data/audit", f), encoding="utf-8"))
    for k, v in part.items():
        if v == "熔炉依旧dark。": v = "熔炉依旧漆黑。"
        d[k] = v
        added += 1
json.dump(d, io.open(os.path.join(BASE, "data/dom_dict2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "TOTAL", len(d))
# 任务标题缺口
objs = json.load(io.open(os.path.join(BASE, "data/audit/quests.json"), encoding="utf-8"))
low = set(k.lower() for k in d)
titles = sorted({o["title"] for o in objs if o.get("title")})
miss = [t for t in titles if t.lower() not in low]
print("TITLES", len(titles), "TITLE_MISSING", len(miss))
io.open(os.path.join(BASE, "data/audit/quest_titles.json"), "w", encoding="utf-8").write(json.dumps(miss, ensure_ascii=False, indent=1))
for t in miss[:25]: print("  ", t)
