# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  var LOG_RULES = ['
assert anchor in s
extra = [
r'    [/Your (.+?) slows the foe \((.+?)s → (.+?)s\)\./gi, "你的$1使敌人减速（$2 秒 → $3 秒）。"],'
r'    [/Your (.+?) weakens the foe\\x27s defenses \((.+?) → (.+?)\)\./gi, "你的$1削弱敌人防御（$2 → $3）。"],'
r'    [/Shakedown: You shake loose (.+?) gold from the enemy\./gi, "搜刮：你从敌人身上抖落 $1 金币。"],'
r'    [/The enemy takes (.+?) damage!/gi, "敌人受到 $1 点伤害！"],'
r'    [/\(Offline catchup\) Suppressed (\\d+) combat log lines\./gi, "（离线追赶）已折叠 $1 条战斗日志。"],'
r'    [/You resist the trap: (.+)!/gi, "你抵抗了陷阱：$1！"],'
r'    [/You resist (.+)!/gi, "你抵抗了：$1！"],'
r'    [/You slip through the world to (.+?)\./gi, "你滑过世界，抵达 $1。"],'
r'    [/^(.+?): you escaped\.?$/i, "$1：你逃脱了。"],'
r'    [/(.+?) from your inventory, severed at Depth (-?\\d+)\./gi, "$1（来自你的背包），于深度 $2 处被割断。"],'
r'    [/(.+?) from the Cosmic Vault, severed at Depth (-?\\d+)\./gi, "$1（来自宇宙金库），于深度 $2 处被割断。"],'
r'    [/Baseline Tier (\\d+) \\((.+?) kills\\)\./gi, "基准 $1 阶（$2 次击杀）。"],'
]
s = s.replace(anchor, anchor + chr(10) + chr(10).join(extra), 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('LOG_RULES_EXTENDED')