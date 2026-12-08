# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
a = s.index('  var ABIL_RULES = [')
b = s.index('  ];', a) + len('  ];')
extra = [
r'    [/Become an? ([A-Za-z ]{3,20})\./gi, "化身为$1。"],'
r'    [/Deal (\d+) flat damage/gi, "造成 $1 点固定伤害"],'
r'    [/and apply ([A-Za-z ]+?) to the enemy for (\d+) seconds/gi, "并对敌人施加$1，持续 $2 秒"],'
r'    [/apply ([A-Za-z ]+?) for (\d+) seconds/gi, "施加$1，持续 $2 秒"],'
r'    [/reduced by enemy DEF/gi, "再减去敌人防御"],'
r'    [/then gain ([A-Za-z ]+?)\./gi, "随后获得$1。"],'
r'    [/stunning the enemy for (\d+) seconds/gi, "使敌人眩晕 $1 秒"],'
r'    [/stunning the enemy/gi, "使敌人眩晕"],'
r'    [/and stunning it for (\d+) seconds/gi, "并使其眩晕 $1 秒"],'
r'    [/Recover (\d+)% of your max (HP|MP)/gi, "恢复你 $1% 的最大 $2"],'
r'    [/Restore your MP to full/gi, "将 MP 回满"],'
r'    [/Spend (\d+)% of your max (HP|MP)/gi, "消耗你 $1% 的最大 $2"],'
r'    [/Spend (\d+) (MP|Power|gold)/gi, "消耗 $1 点 $2"],'
r'    [/Costs (\d+) Power/gi, "消耗 $1 点能量"],'
r'    [/Instantly slays the enemy/gi, "立即击杀敌人"],'
r'    [/Cannot be used on Lurkers/gi, "无法对潜行者使用"],'
r'    [/Cannot be used in combat/gi, "战斗中无法使用"],'
r'    [/Only usable on ([A-Za-z ]+?) tiles/gi, "仅可在$1地块使用"],'
r'    [/Requires at least (\d+) kill/gi, "需要至少 $1 次击杀"],'
r'    [/Requires a mining tile/gi, "需要矿场地块"],'
r'    [/Wanderer only/gi, "仅限旅者"],'
]
block = '  var ABIL_RULES = [' + chr(10) + chr(10).join(extra) + chr(10) + s[a+len('  var ABIL_RULES = [')-0:b]
s = s[:a] + block + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)
print('RULES', s.count('/gi, "'))