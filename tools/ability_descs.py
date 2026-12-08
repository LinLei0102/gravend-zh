# -*- coding: utf-8 -*-
import io, os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
out = set()
for m in re.finditer(r'description:"((?:[^"\\]|\\.){30,700})"', s):
    v = m.group(1)
    if re.search(r"(Requires|Awards|cooldown)", v):
        out.add(v)
lst = sorted(out)
print("ABILITY_DESCS", len(lst))
io.open(os.path.join(BASE, "data/audit/ability_descs.json"), "w", encoding="utf-8").write(json.dumps(lst, ensure_ascii=False, indent=1))
for x in lst[:8]: print("  -", x[:150])
