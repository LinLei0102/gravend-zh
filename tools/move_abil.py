# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
call = ('    var ezA = EXACT[t] || LOWER[t.toLowerCase()];\n'
        '    if (ezA) { stats.exact++; return ezA; }\n'
        '    var az = abilityZh(t);\n'
        '    if (az) { stats.template++; return az; }\n')
assert call in s
s = s.replace(call, '', 1)
anchor = '    // 游戏名：任意大小写、任意上下文统一为「墓终」\n    if (/^gravend$/i.test(t) || /^gravened$/i.test(t)) { stats.exact++; return "墓终"; }\n'
assert anchor in s
s = s.replace(anchor, anchor + call, 1)
# 数值伤害句式
rule_anchor = "    [/Awards (\\d+) (.+?) Tokens?\\.?/gi, \"获得 $1 枚$2代币。\"],"
extra = ("    [/Deal damage equal to (\\d+(?:\\.\\d+)?)% of your (STR|AGI|MAG|DEF|STA|MDEF|HP|MP|EVA)\\.?/gi, \"造成相当于你 $2 的 $1% 伤害\"],\n"
        "    [/Deal damage equal to (.+?)\\./gi, \"造成相当于$1的伤害。\"],\n"
        "    [/Deal (\\d+(?:\\.\\d+)?)% of your (STR|AGI|MAG|DEF|STA)\\.?/gi, \"造成你 $2 的 $1% 伤害\"],\n")
assert rule_anchor in s
s = s.replace(rule_anchor, rule_anchor + '\n' + extra, 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('MOVED_AND_RULES', s.count('abilityZh(t)'))