# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
def t1(s):
    s = s.strip()
    if not s: return ""
    c = s[-1]
    return {".": ".", "!": "!", "?": "?", "。": ".", "！": "!", "？": "?"}.get(c, "")
T = [t1(k) for k in ks]
V = [t1(d[k]) if isinstance(d[k], str) else "" for k in ks]
n = len(ks)
found = []
for k in (-3, -2, -1, 1, 2, 3):
    i = 0
    while i < n - 4:
        ok = 0
        while i + ok < n and i + ok + k < n and T[i + ok] and V[i + ok + k] and T[i + ok] == V[i + ok + k] and T[i+ok] != V[i+ok]:
            ok += 1
        if ok >= 4:
            found.append((i, i + ok - 1, k, ok))
            i += ok
        else:
            i += 1
print("BLOCKS", len(found))
for a, b, k, ln in found:
    print("  block", a, "-", b, "shift", k, "len", ln, "|", repr(ks[a])[:48])
