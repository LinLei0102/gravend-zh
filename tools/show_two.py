# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k in d:
    if k.startswith("A delicious baked potato") or k.startswith("You are being shot at by unseen snipers") or k.startswith("Add 1000000000000"):
        print(repr(k))
        print("   =>", repr(str(d[k])[:120]))
