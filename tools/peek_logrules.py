# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
a = s.index("var LOG_RULES")
seg = s[a:s.index("];", a)]
lines = [l for l in seg.split(chr(10)) if "Baseline" in l or "slows the foe" in l or "from your inventory" in l]
for l in lines: print(l.strip()[:160])
