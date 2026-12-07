# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
def show(a, b):
    for i in range(a, b):
        print(i, repr(ks[i])[:58])
        print("    =>", repr(str(d[ks[i]])[:50]))
print("=== 1805-1818 ===")
show(1805, 1818)
print("=== 5435-5450 ===")
show(5435, 5450)
