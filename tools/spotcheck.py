# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
for a in (1162, 1411, 1611, 1989, 2168, 8943, 11129, 11941):
    print("=== ", a)
    for i in range(a, a + 3):
        print("  ", repr(ks[i])[:56])
        print("     =>", repr(str(d[ks[i]])[:46]))
