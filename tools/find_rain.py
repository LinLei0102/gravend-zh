# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    s = str(v)
    if "雨" in s or "空日" in s or "血液" in s or "雇" in s or "Rank =" in k or "Adjust ranks" in k:
        print(repr(k)[:72], "=>", repr(s)[:52])
