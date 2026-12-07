# -*- coding: utf-8 -*-
import json, os, math
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
L = [len(k) for k in ks]
M = [len(d[k]) if isinstance(d[k], str) else 0 for k in ks]
n = len(ks)
def corr(xs, ys):
    m = len(xs)
    mx = sum(xs) / m; my = sum(ys) / m
    vx = sum((x - mx) ** 2 for x in xs); vy = sum((y - my) ** 2 for y in ys)
    if vx <= 0 or vy <= 0: return 0.0
    return sum((xs[i] - mx) * (ys[i] - my) for i in range(m)) / math.sqrt(vx * vy)
W = 16
bad = []
for a in range(0, n - W):
    xs = L[a:a + W]
    best, bestk = -1, 0
    for k in (-3, -2, -1, 0, 1, 2, 3):
        if a + k < 0 or a + k + W > n: continue
        c = corr(xs, M[a + k:a + k + W])
        if c > best: best, bestk = c, k
    c0 = corr(xs, M[a:a + W])
    if bestk != 0 and best > 0.75 and c0 < 0.55:
        bad.append((a, bestk, round(best, 2), round(c0, 2)))
print("WINDOWS", len(bad))
merged = []
for a, k, b, c in bad:
    if merged and a - merged[-1][1] <= W and merged[-1][2] == k:
        merged[-1] = (merged[-1][0], a, k)
    else:
        merged.append((a, a, k))
print("REGIONS", len(merged))
for a, b, k in merged[:20]:
    print("  region", a, "-", b + W, "shift", k)
