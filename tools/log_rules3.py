# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  var LOG_RULES = ['
assert anchor in s
add = [
r'    [/Baseline Tier (\d+) \(([^()]*?) kills\)\./gi, "基准 $1 阶（$2 次击杀）。"],'
r'    [/(.+?) from your inventory, severed at Depth (-?\d+)\./gi, "$1（来自你的背包），于深度 $2 处被割断。"],'
r'    [/(.+?) from the Cosmic Vault, severed at Depth (-?\d+)\./gi, "$1（来自宇宙金库），于深度 $2 处被割断。"],'
r'    [/Your (.+?) weakens the foe.s defenses \((.+?) → (.+?)\)\./gi, "你的$1削弱敌人防御（$2 → $3）。"],'
r'    [/The enemy takes (.+?) damage!/gi, "敌人受到 $1 点伤害！"],'
r'    [/\(Offline catchup\) Suppressed (\d+) combat log lines\./gi, "（离线补算）已省略 $1 条战斗日志。"],'
r'    [/You resist the trap: (.+)!/gi, "你抵抗了陷阱：$1！"],'
]
s = s.replace(anchor, anchor + chr(10) + chr(10).join(add), 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('ADDED_RULES', s.count('Baseline Tier'))