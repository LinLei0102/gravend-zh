# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
def show(a, b, w=46):
    for i in range(a, b):
        k = repr(ks[i])[:w]
        v = repr(str(d[ks[i]]))[:26]
        print(i, k, "=>", v)
print("=== A 5448-5475 ===")
show(5448, 5475)
print("=== B 1795-1830 ===")
show(1795, 1830, 40)
