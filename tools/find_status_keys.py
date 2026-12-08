# -*- coding: utf-8 -*-
import json, io
d = json.load(io.open(r"D:/自制产物/Gravend 汉化/data/dom_dict2.json", encoding="utf-8"))
for zh in ["中毒", "灼烧", "受审", "护甲破坏"]:
    ks = [k for k, v in d.items() if v == zh][:3]
    print(zh, "->", ks)
