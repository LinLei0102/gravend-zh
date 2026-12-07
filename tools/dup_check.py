# -*- coding: utf-8 -*-
import json, os, collections
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
rev = collections.defaultdict(list)
for k, v in d.items():
    if isinstance(v, str) and len(v) > 3:
        rev[v].append(k)
dups = {v: ks for v, ks in rev.items() if len(ks) > 1}
print("DUPLICATE_VALUES", len(dups))
n = 0
for v, ks in dups.items():
    if len(v) < 8:
        continue
    n += 1
    if n <= 12:
        print("  ", repr(v)[:30], "<=", [k[:34] for k in ks[:3]])
print("SHOWED", n)
