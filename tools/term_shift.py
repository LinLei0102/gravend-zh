# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
def t1(s):
    s = s.strip()
    if not s: return "?"
    c = s[-1]
    return {".": ".", "!": "!", "?": "?", "。": ".", "！": "!", "？": "?"}.get(c, "")
T = [t1(k) for k in ks]
V = [t1(d[k]) if isinstance(d[k], str) else "" for k in ks]
bad = [i for i in range(len(ks)) if T[i] and V[i] and T[i] != V[i]]
print("TERM_BAD", len(bad))
runs, cur = [], []
for i in bad:
    if cur and i - cur[-1] <= 3:
        cur.append(i)
    else:
        if len(cur) >= 2: runs.append((cur[0], cur[-1]))
        cur = [i]
if len(cur) >= 2: runs.append((cur[0], cur[-1]))
print("RUNS", len(runs), [ (a, b, b-a+1) for a,b in runs ])
for a, b in runs:
    print("---", a, b)
    for i in range(max(0,a-1), min(len(ks), b+2)):
        print("   ", i, (T[i] or "-"), "/", (V[i] or "-"), "|", repr(ks[i])[:52])
