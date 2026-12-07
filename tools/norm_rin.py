# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
n = 0
for k, v in d.items():
    if not isinstance(v, str): continue
    nv = re.sub(r"凛(?!恩)", "琳恩", v)
    if nv != v:
        d[k] = nv; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("NORMALIZED", n, "TOTAL", len(d))
