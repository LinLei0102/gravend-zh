# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
known = set(d)
i = s.find("rulesDrawerLabel")
seg = s[i-3000:i+60000]
pairs = {}
for m in re.finditer(r'([a-zA-Z][A-Za-z0-9_]{2,40}):"((?:[^"\\]|\\.){2,300})"', seg):
    k, v = m.group(1), m.group(2)
    if not re.search(r"[A-Za-z]{2,}", v): continue
    if re.search(r"[\u4e00-\u9fff]", v): continue
    if v in known: continue
    pairs[v] = k
print("CARD_UI_MISSING", len(pairs))
vals = sorted(pairs)
for v in vals[:15]: print("  -", v[:100])
json.dump(vals, io.open(os.path.join(BASE, "data/audit/card_gaps.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
