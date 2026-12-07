# -*- coding: utf-8 -*-
import io, re, glob, os, json
BASE = r'D:/自制产物/Gravend 汉化'
try:
    import yaml
    HAS_YAML = True
except Exception:
    HAS_YAML = False
print('YAML_MODULE', HAS_YAML)
BT = chr(96)
mp = {}
for f in glob.glob(BASE + '/data/audit/out_dsc*.json') + glob.glob(BASE + '/data/audit/out_lab*.json'):
    for r in json.load(io.open(f, encoding='utf-8')):
        en, zh = r.get('en',''), (r.get('zh') or '').strip()
        if en and zh: mp[en] = zh
print('MAP', len(mp))
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
pat = re.compile(BT + '([^' + BT + ']{40,40000})' + BT)
BADCHARS = '-?*&!|>%@' + chr(39) + chr(34) + BT
def quote(v):
    if re.search(r'[:#\n]', v) or v[:1] in BADCHARS:
        return chr(34) + v.replace(chr(92), chr(92)*2).replace(chr(34), chr(92)+chr(34)) + chr(34)
    return v
stat = {'n': 0, 'bad': 0}
def fix_block(m):
    body = m.group(1)
    if 'id:' not in body or not re.search(r'^\s*(label|description):', body, re.M):
        return m.group(0)
    lines2 = body.split(chr(10))
    out = []; i = 0; local = 0
    while i < len(lines2):
        ln = lines2[i]
        mt = re.match(r'^(\s*)(label|description):\s*(.*)$', ln)
        if not mt:
            out.append(ln); i += 1; continue
        ind, key, val = mt.group(1), mt.group(2), mt.group(3).strip()
        if val in ('>', '|', '|-', '>-'):
            j = i + 1; parts = []
            while j < len(lines2) and (lines2[j].startswith(ind + '  ') or lines2[j].strip() == ''):
                parts.append(lines2[j].strip()); j += 1
            txt = ' '.join(x for x in parts if x).strip()
            if txt in mp:
                out.append(ind + key + ': ' + quote(mp[txt])); local += 1; i = j; continue
            out.append(ln); i += 1; continue
        txt = val.strip(chr(39) + chr(34))
        if txt in mp:
            out.append(ind + key + ': ' + quote(mp[txt])); local += 1
        else:
            out.append(ln)
        i += 1
    if local and HAS_YAML:
        try:
            yaml.safe_load(chr(10).join(out))
        except Exception:
            stat['bad'] += 1
            return m.group(0)
    stat['n'] += local
    return BT + chr(10).join(out) + BT
res = pat.sub(fix_block, s)
io.open(p, 'w', encoding='utf-8', newline='').write(res)
print('REPLACED', stat['n'], 'BAD_BLOCKS', stat['bad'], 'SIZE', len(res))