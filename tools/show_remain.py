# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
rows = json.load(open(os.path.join(BASE, "data/audit/remain.json"), encoding="utf-8"))
print("N", len(rows))
for s in rows[:96]:
    print(" -", s[:100])
