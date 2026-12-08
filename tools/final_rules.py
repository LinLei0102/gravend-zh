# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  var LOG_RULES = ['
add = [
r'    [/(\d+) cards shown/gi, "$1 张卡牌"],'
r'    [/(\d+) card shown/gi, "$1 张卡牌"],'
]
s = s.replace(anchor, anchor + chr(10) + chr(10).join(add), 1)
marker = '    // 通用：任意形态的 "(on penetration)" 标签'
golem = []
golem.append('    // "Golem (Job)"：括号内职业名也要译')
golem.append('    var mg = t.match(/^Golems? \\((.+?)\\)$/i);')
golem.append('    if (mg) { var mz = EXACT[mg[1]] || LOWER[mg[1].toLowerCase()] || mg[1]; return "魔像（" + mz + "）"; }')
s = s.replace(marker, chr(10).join(golem) + chr(10) + marker, 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('FINAL_RULES_OK')