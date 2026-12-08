# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
a = s.index('  var ABIL_RULES = [')
b = s.index('  ];', a) + len('  ];')
rules = [
r'    [/(\d+(?:\.\d+)?)-second cooldown\.?/gi, "$1 秒冷却。"],'
r'    [/(\d+)-minute cooldown\.?/gi, "$1 分钟冷却。"],'
r'    [/(\d+) minute cooldown\.?/gi, "$1 分钟冷却。"],'
r'    [/Requires proving your (.+?) and having (\d+) combat golems\./gi, "需要证明你的$1，且战斗魔像数为 $2。"],'
r'    [/Instantly finish off any enemy, including (.+?), if they have (\d+)% or less of their max (.+?) remaining\./gi, "若敌人的$3不高于其上限的 $2%，立即将其击杀（包括$1）。"],'
r'    [/Instantly finish off an? non-(.+?) enemy if they have (\d+)% or less of their max (.+?) remaining\./gi, "若非$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],'
r'    [/Instantly finish off an? (.+?) enemy if they have (\d+)% or less of their max (.+?) remaining\./gi, "若$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],'
r'    [/Awards (\d+) (.+?) Tokens?\.?/gi, "获得 $1 枚$2代币。"],'
r'    [/Deal damage equal to (\d+(?:\.\d+)?)% of your (STR|AGI|MAG|DEF|STA|MDEF|HP|MP|EVA)\.?/gi, "造成相当于你 $2 的 $1% 伤害。"],'
r'    [/Deal (\d+(?:\.\d+)?)% of your (STR|AGI|MAG|DEF|STA)\.?/gi, "造成你 $2 的 $1% 伤害"],'
r'    [/Deal damage equal to (.+?)\./gi, "造成相当于$1的伤害。"],'
r'    [/^([A-Za-z\u4e00-\u9fff ]{3,20}) Only:/i, "仅限$1："],'
r'    [/Usable only in combat,? (?:and )?only in dungeons\.?/gi, "仅战斗中、仅地牢内可用。"],'
r'    [/Usable only in combat\.?/gi, "仅战斗中可用。"],'
r'    [/Usable anytime\.?/gi, "随时可用。"],'
r'    [/Usable only on (.+?)\./gi, "仅在$1可用。"],'
r'    [/Ignores enemy defen[cs]e\.?/gi, "无视敌人防御。"],'
r'    [/ignoring enemy (?:DEF|defen[cs]e)/gi, "无视敌人防御"],'
r'    [/Ignores DEF\.?/gi, "无视防御。"],'
r'    [/Requires ([A-Za-z ]+?) to be unlocked\.?/gi, "需要已解锁$1。"],'
r'    [/Requires power\.?/gi, "需要电力。"],'
r'    [/ Costs (\d+) MP\.?/gi, " 消耗 $1 点 MP。"],'
r'    [/No cooldown\.?/gi, "无冷却。"],'
]
block = '  var ABIL_RULES = [' + chr(10) + chr(10).join(rules) + chr(10) + '  ];'
s = s[:a] + block + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)
print('RULES_OK', s.count('ABIL_RULES'))