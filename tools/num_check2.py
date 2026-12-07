# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
def nums(s):
    out = set()
    for m in re.finditer(r"(\d[\d,\.]*)\s*([kKmM])?", s):
        raw = m.group(1).replace(",", "").rstrip(".")
        try:
            v = float(raw)
        except ValueError:
            continue
        mult = {"k": 1e3, "m": 1e6}.get((m.group(2) or "").lower(), 1)
        out.add(int(v * mult))
    return out
bad = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kn, vn = nums(k), nums(v)
    if kn and vn and not (kn & vn):
        bad.append((k, v, sorted(kn)[:4], sorted(vn)[:4]))
print("REAL_NUM_MISMATCH", len(bad))
for k, v, kn, vn in bad[:12]:
    print("  ", repr(k)[:52], "| EN", kn, "| ZH", vn)
