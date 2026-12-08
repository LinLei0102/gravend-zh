# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
a = s.index("var ABIL_RULES")
seg = s[a:s.index("];", a)]
print("LINES", seg.count(chr(10) + "    [/"))
print(seg[:300])
