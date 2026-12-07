# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
raw = [(1162,1179),(1411,1452),(1459,1482),(1611,1629),(1989,2025),(2168,2185),
       (5256,5333),(5353,5415),(5556,5590),(8943,8959),(11129,11147),(11236,11253),(11941,11957)]
ranges = []
for a, b in raw:
    a2, b2 = max(0, a - 2), min(len(ks) - 1, b + 2)
    if ranges and a2 <= ranges[-1][1] + 1:
        ranges[-1] = (ranges[-1][0], max(ranges[-1][1], b2))
    else:
        ranges.append((a2, b2))
idx = []
for a, b in ranges:
    idx.extend(range(a, b + 1))
print("RANGES", ranges)
print("TOTAL_ENTRIES", len(idx))
out = os.path.join(BASE, "data/audit")
rows = [{"i": i, "en": ks[i]} for i in idx]
N = 6
size = (len(rows) + N - 1) // N
for c in range(N):
    part = rows[c*size:(c+1)*size]
    if part:
        json.dump(part, open(os.path.join(out, "in_sw%d.json" % c), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print("chunk", c, len(part), part[0]["i"], part[-1]["i"])
