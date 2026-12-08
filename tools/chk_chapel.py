# -*- coding: utf-8 -*-
import json, io
d = json.load(io.open(r"D:/自制产物/Gravend 汉化/data/dom_dict2.json", encoding="utf-8"))
hits = [k for k in d if "frost-buried" in k or "chapel" in k.lower()]
print("HITS", len(hits))
for h in hits[:5]: print("  K:", h[:80], "=>", d[h][:40])
