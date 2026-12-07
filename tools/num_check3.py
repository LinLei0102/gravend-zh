# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
PAT = re.compile(r"(\d[\d,\.]*)(?:\s*([kKmM])_(?!_))?")
def nums(s):
    out = set()
    for m in re.finditer(r"(\d[\d,\.]*)(\s*[kKmM](?![A-Za-z]))?", s):
        raw = m.group(1).replace(",", "").rstrip(".")
        try:
            v = float(raw)
        except ValueError:
            continue
        suf = (m.group(2) or "").strip().lower()
        mult = {"k": 1e3, "m": 1e6}.get(suf, 1)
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
for k, v, kn, vn in bad[:15]:
    print("  ", repr(k)[:56], "| EN", kn, "| ZH", vn)
