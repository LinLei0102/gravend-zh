# -*- coding: utf-8 -*-
import json, io, os
BASE = r"D:/自制产物/Gravend 汉化"
b = json.load(io.open(os.path.join(BASE, "data/audit/data_gaps.json"), encoding="utf-8"))
allv = []
for k in ["description", "name", "title", "text", "label", "hint", "effect"]:
    for v in b.get(k, []):
        if v not in allv: allv.append(v)
print("ALL", len(allv))
allv.sort(key=len)
n = 4
size = (len(allv) + n - 1) // n
for i in range(n):
    part = allv[i*size:(i+1)*size]
    io.open(os.path.join(BASE, "data/audit/slice_%s.json" % "ABCD"[i]), "w", encoding="utf-8").write(
        json.dumps(part, ensure_ascii=False, indent=1))
    print("slice", "ABCD"[i], len(part), "chars", sum(len(x) for x in part))
