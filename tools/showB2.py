# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
for i in range(1815, 1832):
    print("[" + str(i) + "]", ks[i].replace("\n", " | ")[:300])
    print()
