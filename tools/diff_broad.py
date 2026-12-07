# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
src = open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pat = re.compile(r'"((?:[^"\\]|\\.){12,140})"')
cand, seen = [], set()
for m in pat.finditer(src):
    s = m.group(1)
    if s in d or s in seen: continue
    if re.search(r"(className|http|function|=>|\bpx-|\\bvar\\b|React)", s): continue
    if not re.match(r"^[A-Z][A-Za-z0-9 ,'\.\!\?\-…:;\"“”()]{11,138}$", s): continue
    if len(s.split()) < 3: continue
    if not re.search(r"[.!?\"]$", s): continue
    seen.add(s); cand.append(s)
print("BROAD_MISSING", len(cand))
for s in cand[:10]:
    print("  ", s[:90])
