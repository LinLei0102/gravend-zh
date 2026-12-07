# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
src = open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pat = re.compile(r'"((?:[^"\\]|\\.){4,90})"')
START = re.compile(r"^(I'll|I will|I |Let's|Let me|Tell|Ask|Try|Go |Speak|Talk|Give|Take|Leave|Follow|Wait|Yes|No|Maybe|Sure|Okay|Alright)\b")
missing, seen = [], set()
for m in pat.finditer(src):
    s = m.group(1)
    if s in d or s in seen:
        continue
    if not START.match(s):
        continue
    if re.search(r"[{}$<>=\\]|className|http|\\n\\n", s):
        continue
    if not re.match(r"^[A-Za-z][A-Za-z0-9 ,'\.\!\?\-…]{3,88}$", s):
        continue
    seen.add(s); missing.append(s)
print("MISSING_CANDIDATES", len(missing))
for s in missing[:40]:
    print("  ", s)
json.dump(missing, open(os.path.join(BASE, "data/audit/missing_options.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
