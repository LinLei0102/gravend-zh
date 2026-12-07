# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
for i in range(1799, 1862):
    en = ks[i].replace("\n", " ")[:64]
    zh = str(d[ks[i]]).replace("\n", " ")[:34]
    print(i, "EN:", en)
    print("   ZH:", zh)
