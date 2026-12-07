# -*- coding: utf-8 -*-
import io, json, os
BASE = r'D:/自制产物/Gravend 汉化'
blocks = json.load(io.open(BASE + '/data/audit/locale_blocks.json', encoding='utf-8'))
os.makedirs(BASE + '/data/locale', exist_ok=True)
meta = []
groups = []
cur = []
size = 0
for i, (name, body) in enumerate(blocks):
    io.open(BASE + '/data/locale/in_%d.yml' % i, 'w', encoding='utf-8').write(body)
    meta.append({'i': i, 'name': name, 'lines': body.count(chr(10)) + 1})
    cur.append(i)
    size += body.count(chr(10)) + 1
    if size > 260:
        groups.append(cur); cur = []; size = 0
if cur: groups.append(cur)
json.dump(meta, io.open(BASE + '/data/locale/meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(groups, io.open(BASE + '/data/locale/groups.json', 'w', encoding='utf-8'))
print('BLOCKS', len(meta), 'GROUPS', [len(g) for g in groups])
for i, m in enumerate(meta):
    print(i, m['lines'], m['name'].split('/')[-1])