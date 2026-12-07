# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
for a in (1162, 11131):
    print("===", a)
    for i in range(a, a + 6):
        print("  ", repr(ks[i])[:44], "=>", repr(str(d[ks[i]])[:30]))
