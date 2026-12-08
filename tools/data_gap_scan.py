# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r'D:/自制产物/Gravend 汉化'
BT = chr(96)
s = io.open(BASE + '/dist/assets/index-dyHaWIeK.js', encoding='utf-8').read()
d = json.load(io.open(os.path.join(BASE, 'data/dom_dict2.json'), encoding='utf-8'))
known = set(d)
def eng(v):
    v = v.strip()
    if len(v) < 3: return None
    if re.search(r'[\u4e00-\u9fff]', v): return None
    if not re.search(r'[A-Za-z]{2,}', v): return None
    if v.startswith('http') or v.startswith('/') or v.startswith('./'): return None
    if re.search(r'^[a-z0-9_-]+$', v): return None
    return v
fields = ['description','name','text','label','effect','flavor','summary','title','hint']
buckets = {}
for f in fields:
    vals = set()
    for m in re.finditer(f + r':"((?:[^"\\\\]|\\\\.){3,900})"', s):
        v = eng(m.group(1))
        if v and v not in known: vals.add(v)
    for m in re.finditer(f + ':' + BT + '([^' + BT + ']{3,900})' + BT, s):
        v = eng(m.group(1))
        if v and v not in known: vals.add(v)
    buckets[f] = sorted(vals)
    print(f, len(vals))
allv = set()
for v in buckets.values(): allv.update(v)
print('TOTAL_UNIQUE_MISSING', len(allv))
json.dump(buckets, io.open(os.path.join(BASE, 'data/audit/data_gaps.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)