# -*- coding: utf-8 -*-
import io, re
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
start = s.index('  // —— 技能/状态描述')
end = s.index('  function translate(raw) {')
new = []
new.append('  // —— 技能/状态描述：英文骨架（可夹杂已译中文词）→ 中文 ——')
new.append('  var ABIL_RULES = [')
new.append(r'    [/(\\d+(?:\\.\\d+)?)-second cooldown\\.?/gi, "$1 秒冷却。"],')
new.append(r'    [/(\\d+)-minute cooldown\\.?/gi, "$1 分钟冷却。"],')
new.append(r'    [/(\\d+) minute cooldown\\.?/gi, "$1 分钟冷却。"],')
new.append(r'    [/Requires proving your (.+?) and having (\\d+) combat golems\\./gi, "需要证明你的$1，且战斗魔像数为 $2。"],')
new.append(r'    [/Instantly finish off any enemy, including (.+?), if they have (\\d+)% or less of their max (.+?) remaining\\./gi, "若敌人的$3不高于其上限的 $2%，立即将其击杀（包括$1）。"],')
new.append(r'    [/Instantly finish off an? non-(.+?) enemy if they have (\\d+)% or less of their max (.+?) remaining\\./gi, "若非$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],')
new.append(r'    [/Instantly finish off an? (.+?) enemy if they have (\\d+)% or less of their max (.+?) remaining\\./gi, "若$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],')
new.append(r'    [/Awards (\\d+) (.+?) Tokens?\\.?/gi, "获得 $1 枚$2代币。"],')
new.append(r'    [/^([A-Za-z\\u4e00-\\u9fff ]{3,20}) Only:/i, "仅限$1："],')
new.append(r'    [/Usable only in combat,? (?:and )?only in dungeons\\.?/gi, "仅战斗中、仅地牢内可用。"],')
new.append(r'    [/Usable only in combat\\.?/gi, "仅战斗中可用。"],')
new.append(r'    [/Usable anytime\\.?/gi, "随时可用。"],')
new.append(r'    [/Usable only on (.+?)\\./gi, "仅在$1可用。"],')
new.append(r'    [/Ignores enemy defen[cs]e\\.?/gi, "无视敌人防御。"],')
new.append(r'    [/ignoring enemy (?:DEF|defense)\\.?/gi, "无视敌人防御。"],')
new.append(r'    [/Ignores DEF\\.?/gi, "无视防御。"],')
new.append(r'    [/Requires ([A-Za-z ]+?) to be unlocked\\.?/gi, "需要已解锁$1。"],')
new.append(r'    [/Requires power\\.?/gi, "需要电力。"],')
new.append(r'    [/ Costs (\\d+) MP\\.?/gi, " 消耗 $1 点 MP。"],')
new.append(r'    [/No cooldown\\.?/gi, "无冷却。"],')
new.append('  ];')
new.append('  function abilityZh(t) {')
new.append('    if (!/(cooldown|Usable|Awards|Requires|Only:|finish off)/i.test(t)) return null;')
new.append('    var x = t, hit = false;')
new.append('    for (var i = 0; i < ABIL_RULES.length; i++) {')
new.append('      var before = x;')
new.append('      x = x.replace(ABIL_RULES[i][0], ABIL_RULES[i][1]);')
new.append('      if (x !== before) hit = true;')
new.append('    }')
new.append('    if (!hit) return null;')
new.append('    x = x.replace(/([\\u4e00-\\u9fff]) +(?=[\\u4e00-\\u9fff])/g, "$1");')
new.append('    x = x.replace(/\\s+([，。：；])/g, "$1");')
new.append('    return x;')
new.append('  }')
new.append('')
s = s[:start] + '\n'.join(new) + '\n' + s[end:]
old_call = '    var az = abilityZh(t);\n    if (az) { stats.template++; return az; }\n'
new_call = ('    var ezA = EXACT[t] || LOWER[t.toLowerCase()];\n'
            '    if (ezA) { stats.exact++; return ezA; }\n'
            '    var az = abilityZh(t);\n'
            '    if (az) { stats.template++; return az; }\n')
assert old_call in s
s = s.replace(old_call, new_call, 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('REBUILT_ABILITY_ZH')