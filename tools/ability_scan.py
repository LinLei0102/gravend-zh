# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r'D:/自制产物/Gravend 汉化'
BT = chr(96)
s = io.open(os.path.join(BASE, 'dist/assets/index-dyHaWIeK.js'), encoding='utf-8').read()
cands = set()
pat = re.compile(BT + '([^' + BT + ']{25,600}?)' + BT)
KEY = re.compile(r'(cooldown|Instantly|Awards |proving|Requires|golems|remaining|Token)', re.I)
for m in pat.finditer(s):
    v = m.group(1)
    if not KEY.search(v): continue
    if not re.search(r'[\u4e00-\u9fff]', v): continue
    if v.count(' ') < 3: continue
    cands.add(v.strip())
out = sorted(cands)
print('CANDIDATES', len(out))
io.open(os.path.join(BASE, 'data/audit/ability_mixed.json'), 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:10]: print('  ', x[:120])