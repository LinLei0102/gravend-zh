# -*- coding: utf-8 -*-
import io
p = r'D:/自制产物/Gravend 汉化/tools/dom_patch_template.js'
s = io.open(p, encoding='utf-8').read()
anchor = '  function translate(raw) {'
helper = []
helper.append('  function normLookup(t) {')
helper.append('    var v = t.replace(/\\s+/g, " ").trim();')
helper.append('    var w = v.replace(/\\.(?=[A-Z])/g, ". ");')
helper.append('    var cands = [v, w, v.replace(/\\.$/, ""), w.replace(/\\.$/, "")];')
helper.append('    for (var i = 0; i < cands.length; i++) {')
helper.append('      var c = cands[i];')
helper.append('      var hit = EXACT[c] || LOWER[c.toLowerCase()];')
helper.append('      if (hit) { stats.exact++; return hit; }')
helper.append('    }')
helper.append('    return null;')
helper.append('  }')
s = s.replace(anchor, chr(10).join(helper) + chr(10) + anchor, 1)
marker = '    if (/^[.。]\\s+/.test(t)) {'
call = '    var nrm = normLookup(t);' + chr(10) + '    if (nrm) return nrm;' + chr(10)
s = s.replace(marker, call + marker, 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('NORMLOOKUP_ADDED', 'normLookup' in s)