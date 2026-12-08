# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r'D:/自制产物/Gravend 汉化'
DL = chr(36) + '{'
s = io.open(BASE + '/dist/assets/index-dyHaWIeK.js', encoding='utf-8').read()
d = json.load(io.open(os.path.join(BASE, 'data/dom_dict2.json'), encoding='utf-8'))
known = set(d)
out = set()
pat = re.compile(r'"([^"\\]{10,300}?)"')
for m in pat.finditer(s):
    v = m.group(1)
    if '{' not in v: continue
    if DL in v: continue
    if not re.search(r'[A-Za-z]{3,}', v): continue
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if v in known: continue
    if not re.search(r'\{[A-Za-z]', v): continue
    out.add(v)
vals = sorted(out)
print('TPL_MISSING', len(vals))
for v in vals[:18]: print('  -', v[:110])
io.open(os.path.join(BASE, 'data/audit/tpl_gaps.json'), 'w', encoding='utf-8').write(json.dumps(vals, ensure_ascii=False, indent=1))