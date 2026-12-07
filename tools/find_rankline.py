# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "Rank = purchased" in k or ("rank cost" in k and "refund" in k):
        print("KEY:", repr(k))
        print("VAL:", repr(v))
