# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
n = 0
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kq = k.strip().startswith('"')
    vq = v.strip().startswith("“") or v.strip().startswith('"')
    if kq and not vq and len(k) <= 60:
        n += 1
        print(repr(k)[:52], "=>", repr(v)[:36])
print("COUNT", n)
