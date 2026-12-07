# -*- coding: utf-8 -*-
import json, io, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(io.open(p, encoding="utf-8"))
drop = [k for k in d if "UNOWNED" in k and "{" in k] + [k for k in d if "OWNED" in k and "{" in k]
for k in set(drop):
    d.pop(k, None)
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DROPPED", sorted(set(drop))[:8], "TOTAL", len(d))
