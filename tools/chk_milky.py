# -*- coding: utf-8 -*-
import json, io
d = json.load(io.open(r"D:/自制产物/Gravend 汉化/data/dom_dict2.json", encoding="utf-8"))
hits = {k: v for k, v in d.items() if "milky_way" in k or "milky_way" in (v or "")}
print("HITS", len(hits))
for k, v in list(hits.items())[:8]:
    print("  K:", repr(k)[:60], "=>", repr(v)[:40])
