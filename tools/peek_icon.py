# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
for i, l in enumerate(io.open(p, encoding="utf-8").read().split(chr(10)), 1):
    if "milky" in l or "a-z0-9" in l and "test(raw" in l:
        print(i, repr(l)[:220])
