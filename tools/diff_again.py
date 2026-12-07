# -*- coding: utf-8 -*-
import json, os, re, collections
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
src = open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pat = re.compile(r'"((?:[^"\\]|\\.){8,160})"')
cand, seen = [], set()
for m in pat.finditer(src):
    s = m.group(1)
    if s in d or s in seen: continue
    if not re.match(r"^[A-Z][A-Za-z0-9 ,'\.\!\?\-…:;\"“”()/{}$]{7,158}$", s): continue
    if len(s.split()) < 2: continue
    seen.add(s); cand.append(s)
print("RAW", len(cand))
code = [s for s in cand if re.search(r"(className|=>|function|\bpx-|WebGL|deprecated|Invalid |YAML|Type object|React|Provider|batching|Zod|parse)", s)]
text = [s for s in cand if s not in code]
print("CODE_LIKE", len(code), "TEXT_LIKE", len(text))
json.dump(text, open(os.path.join(BASE, "data/audit/remain.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for s in text[:25]:
    print("  -", s[:104])
