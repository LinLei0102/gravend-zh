# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
known = set(d)
pat = re.compile(r'"((?:cracked|empty|atrophic|desert|drowned|fungal|liminal|immutable|authentic|system|ui|common)[a-zA-Z0-9_.]{2,80})"\s*:\s*"((?:[^"\\]|\\.){20,900})"')
miss = {}
for m in pat.finditer(s):
    k, v = m.group(1), m.group(2)
    if re.search(r"[\u4e00-\u9fff]", v): continue
    if v in known: continue
    miss[k] = v
vals = sorted(set(miss.values()))
print("KEYS", len(miss), "UNIQUE", len(vals))
json.dump(vals, io.open(os.path.join(BASE, "data/audit/dungeon_gaps.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for v in vals[:5]: print("  -", v[:100])
