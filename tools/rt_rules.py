# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  var LOG_RULES = ['
add = [
r'    [/Cosmic Vault \((\d+)% of sealed gear\)/gi, "宇宙金库（封印装备的 $1%）"],'
r'    [/Golem \(([A-Za-z ]+)\)/g, "魔像（$1）"],'
r'    [/AP cost increases by (\d+)%/gi, "AP 费用增加 $1%"],'
r'    [/you own \((.+?)\)\./gi, "你所拥有的（$1）。"],'
r'    [/([\d.]+k?) (AP|items|Plancks|Reality)\/hr\b/g, "$1 $2/小时"],'
]
s = s.replace(anchor, anchor + chr(10) + chr(10).join(add), 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('RUNTIME_RULES_ADDED')