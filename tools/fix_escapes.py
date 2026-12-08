# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
lines = io.open(p, encoding="utf-8").read().split(chr(10))
out = []
fixed = 0
for l in lines:
    if "[\\\\u4e00-\\\\u9fff]" in l:
        out.append(l.replace("[\\\\u4e00-\\\\u9fff]", "[\\u4e00-\\u9fff]"))
        fixed += 1
    elif "(?=[\\\\u4e00-\\\\u9fff])" in l:
        out.append(l.replace("(?=[\\\\u4e00-\\\\u9fff])", "(?=[\\u4e00-\\u9fff])"))
        fixed += 1
    else:
        out.append(l)
io.open(p, "w", encoding="utf-8").write(chr(10).join(out))
print("FIXED_LINES", fixed)
