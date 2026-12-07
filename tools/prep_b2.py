# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
added = 0
for i in range(8):
    rows = json.load(open(os.path.join(BASE, "data/audit/out_big%d.json" % i), encoding="utf-8"))
    for r in rows:
        en, zh = r.get("en", ""), (r.get("zh") or "").strip()
        if en and zh:
            if en not in d: added += 1
            d[en] = zh
REP = [("银之城", "白银之城"), ("银城", "白银之城"), ("永墓", "永寂归所"), ("质疑之神", "受质疑之神"), ("凛", "琳恩"), ("阈镇", "门槛镇")]
for k, v in list(d.items()):
    if not isinstance(v, str): continue
    nv = v
    for a, b in REP: nv = nv.replace(a, b)
    d[k] = nv
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

src = open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pat = re.compile(r'"((?:[^"\\]|\\.){12,140})"')
cand, seen = [], set()
for m in pat.finditer(src):
    s = m.group(1)
    if s in d or s in seen: continue
    if re.search(r"(className|http|function|=>|\bpx-|\bvar\b|React|YAML|Type object)", s): continue
    if not re.match(r"^[A-Z][A-Za-z0-9 ,'\.\!\?\-…:;\"“”()]{11,138}$", s): continue
    if len(s.split()) < 3: continue
    if not re.search(r"[.!?\"]$", s): continue
    seen.add(s); cand.append(s)
print("REMAIN", len(cand), "ADDED", added, "TOTAL", len(d))
out = os.path.join(BASE, "data/audit")
N = 8
size = (len(cand) + N - 1) // N
for c in range(N):
    part = cand[c*size:(c+1)*size]
    if part:
        json.dump([{"i": j, "en": s} for j, s in enumerate(part)], open(os.path.join(out, "in_b2_%d.json" % c), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("CHUNK", size)
