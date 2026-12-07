# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "Adjust ranks" in k or "Rank =" in k or ("Golem" in k and "gold" in k) or "Prestige at full price" in k:
        print(repr(k)[:110])
        print("   =>", repr(str(v))[:110])
