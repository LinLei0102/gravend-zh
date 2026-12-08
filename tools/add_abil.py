# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  function translate(raw) {'
js = []
js.append('  // —— 技能/状态描述：英文骨架 → 中文（覆盖冷却、可用条件、消耗等固定成分） ——')
js.append('  var ABIL_RULES = [')
js.append(r'    [/^(\d+(?:\.\d+)?)-second cooldown\.?/i, "$1 秒冷却。"],')
js.append(r'    [/^(\d+)-minute cooldown\.?/i, "$1 分钟冷却。"],')
js.append(r'    [/^(\d+) minute cooldown\.?/i, "$1 分钟冷却。"],')
js.append(r'    [/^No cooldown\.?/i, "无冷却。"],')
js.append(r'    [/Usable only in combat,? (?:and )?only in dungeons\.?/gi, "仅战斗中、仅地牢内可用。"],')
js.append(r'    [/Usable only in combat\.?/gi, "仅战斗中可用。"],')
js.append(r'    [/Usable anytime\.?/gi, "随时可用。"],')
js.append(r'    [/Usable only on ([^.]+?)\.?/gi, "仅在$1可用。"],')
js.append(r'    [/Ignores enemy defen[cs]e\.?/gi, "无视敌人防御。"],')
js.append(r'    [/Ignores DEF\.?/gi, "无视防御。"],')
js.append(r'    [/Requires ([A-Za-z ]+?) to be unlocked\.?/gi, "需要已解锁$1。"],')
js.append(r'    [/Requires power\.?/gi, "需要电力。"],')
js.append(r'    [/ Costs (\d+) MP\.?/gi, " 消耗 $1 点 MP。"],')
js.append(r'    [/Costs (\d+) MP\.?/gi, "消耗 $1 点 MP。"],')
js.append(r'    [/^([A-Za-z\x27 ]{3,30}) Only:/i, "仅限$1："],')
js.append('  ];')
js.append('  function abilityZh(t) {')
js.append('    if (!/(cooldown|Usable|Awards|Requires|Only:)/i.test(t)) return null;')
js.append('    var x = t, hit = false;')
js.append('    for (var i = 0; i < ABIL_RULES.length; i++) {')
js.append('      var before = x;')
js.append('      x = x.replace(ABIL_RULES[i][0], ABIL_RULES[i][1]);')
js.append('      if (x !== before) hit = true;')
js.append('    }')
js.append('    if (!hit) return null;')
js.append('    x = x.replace(/([\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])/g, "$1");')
js.append('    return x;')
js.append('  }')
js.append('')
assert anchor in s
s = s.replace(anchor, '\n'.join(js) + '\n' + anchor, 1)
# 在 translate 里紧跟 LOG_RULES 之后调用
marker = '    var mpen2 = t.match'
call = '    var az = abilityZh(t);\n    if (az) { stats.template++; return az; }\n'
assert marker in s
s = s.replace(marker, call + marker, 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('ABILITY_TRANSLATOR_ADDED', 'abilityZh' in s)