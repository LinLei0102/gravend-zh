# -*- coding: utf-8 -*-
import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
old = r'[/AP cost increases by (\d+)%/gi, "AP 费用增加 $1%"],'
new = (r'[/AP cost increases by (\d+)%.*?every (\d+) (.+?) 魔像 you own \((.+?), \+([\d.]+k?%)\)\./gi, '
       r'"AP 费用每拥有 $2 个$3魔像增加 $1%（当前 $4，+$5）。"],')
assert old in s
s = s.replace(old, new, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("AP_RULE_FIXED")
