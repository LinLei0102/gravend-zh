# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
long_short, short_long = [], []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kl, vl = len(k), len(v.strip())
    if kl >= 60 and vl <= 14:
        long_short.append((k, v))
    if kl <= 20 and vl >= 40:
        short_long.append((k, v))
print("LONG_KEY_SHORT_VALUE", len(long_short))
print("SHORT_KEY_LONG_VALUE", len(short_long))
for k, v in long_short[:12]:
    print(" L|", repr(k)[:56], "=>", repr(v)[:30])
for k, v in short_long[:12]:
    print(" S|", repr(k)[:30], "=>", repr(v)[:44])
