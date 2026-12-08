# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
vals = json.load(io.open(os.path.join(BASE, "data/audit/card_gaps.json"), encoding="utf-8"))
def ok(v):
    v = v.strip()
    if len(v) < 4: return False
    if re.match(r"^__.*__$", v): return False
    if re.match(r"^[0-9.]+(px|vh|vw|rem|em|%)$", v): return False
    if re.match(r"^[a-z][a-z0-9_-]{0,6}$", v): return False
    if not re.search(r"[A-Za-z]", v): return False
    if not re.search(r"[A-Za-z]{2,}", v): return False
    return True
keep = [v for v in vals if ok(v)]
print("KEPT", len(keep))
n = 3
size = (len(keep) + n - 1) // n
for i in range(n):
    part = keep[i*size:(i+1)*size]
    io.open(os.path.join(BASE, "data/audit/cslice_%s.json" % "ABC"[i]), "w", encoding="utf-8").write(
        json.dumps(part, ensure_ascii=False, indent=1))
    print("slice", "ABC"[i], len(part))
