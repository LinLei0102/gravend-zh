# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
num = re.compile(r"\d[\d,\.]*")
bad = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kn = set(n.replace(",", "") for n in num.findall(k))
    vn = set(n.replace(",", "") for n in num.findall(v))
    if kn and vn and not (kn & vn):
        bad.append((k, v))
print("NUM_MISMATCH", len(bad))
for k, v in bad[:15]:
    print("  ", repr(k)[:56], "=>", repr(v)[:40])
