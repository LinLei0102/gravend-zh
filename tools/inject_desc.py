# -*- coding: utf-8 -*-
import io, json, os, re, glob
BASE = r'D:/自制产物/Gravend 汉化'
mp = {}
for f in glob.glob(BASE + '/data/audit/out_dsc*.json'):
    for r in json.load(io.open(f, encoding='utf-8')):
        en, zh = r.get('en', ''), (r.get('zh') or '').strip()
        if en and zh:
            mp[en] = zh
print('MAP', len(mp))
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
def quote(v):
    if re.search(r'[:#]\s|^[\-?*&!|>%@`\'"]', v):
        return chr(34) + v.replace(chr(34), chr(92) + chr(34)) + chr(34)
    return v
out = []
i = 0
n_single = n_block = 0
pat = re.compile(r'description: (?:[|>]\n)?')
while True:
    m = pat.search(s, i)
    if not m:
        out.append(s[i:]); break
    out.append(s[i:m.start()])
    is_block = '|' in m.group(0) or '>' in m.group(0)
    if is_block:
        j = m.end()
        lines_ = []
        while j < len(s):
            e = s.find(chr(10), j)
            if e < 0: e = len(s)
            ln = s[j:e]
            if ln.startswith('  ') or ln.strip() == '':
                lines_.append(ln.strip()); j = e + 1
            else:
                break
        txt = ' '.join(x for x in lines_ if x).strip()
        if txt in mp:
            out.append('description: ' + quote(mp[txt]) + chr(10)); n_block += 1
        else:
            out.append(s[m.start():j])
        i = j
    else:
        e = s.find(chr(10), m.end())
        if e < 0: e = len(s)
        raw = s[m.end():e]
        txt = raw.strip().strip(chr(39) + chr(34))
        if txt in mp:
            out.append('description: ' + quote(mp[txt])); n_single += 1
        else:
            out.append(s[m.start():e])
        i = e
res = ''.join(out)
io.open(p, 'w', encoding='utf-8', newline='').write(res)
print('REPLACED single', n_single, 'block', n_block, 'SIZE', len(res))