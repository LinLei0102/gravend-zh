# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
lines = io.open(p, encoding="utf-8").read().split(chr(10))
start = next(i for i, l in enumerate(lines) if l.strip().startswith("function translate(raw)"))
for i in range(start, start + 40):
    print(i + 1, lines[i][:110])
