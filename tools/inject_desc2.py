# -*- coding: utf-8 -*-
import io, json, os, re, glob
BASE = r'D:/自制产物/Gravend 汉化'
mp = {}
for f in glob.glob(BASE + '/data/audit/out_dsc*.json'):
    for r in json.load(io.open(f, encoding='utf-8')):
        en, zh = r.get('en', ''), (r.get('zh') or '').strip()
        if en and zh: mp[en] = zh
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
def quote(v):
    if re.search(r'[:#]\s', v) or v[:1] in '-?*&!|>%@' + chr(39) + chr(34) + chr(96):
        return chr(34) + v.replace(chr(92), chr(92)*2).replace(chr(34), chr(92)+chr(34)) + chr(34)
    return v
out = []; i = 0; n = 0
pat = re.compile(r'(\n\s{0,6})description: (?!\n)([^\n|>][^\n]{2,400})')
while True:
    m = pat.search(s, i)
    if not m: out.append(s[i:]); break
    out.append(s[i:m.start()])
    raw = m.group(2)
    txt = raw.strip().strip(chr(39) + chr(34))
    if txt in mp:
        out.append(m.group(1) + 'description: ' + quote(mp[txt])); n += 1
    else:
        out.append(m.group(0))
    i = m.end()
res = ''.join(out)
io.open(p, 'w', encoding='utf-8', newline='').write(res)
print('REPLACED', n, 'SIZE', len(res))