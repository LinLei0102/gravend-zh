# -*- coding: utf-8 -*-
import io, os, json, shutil
BASE = r'D:/自制产物/Gravend 汉化'
meta = json.load(io.open(BASE + '/data/locale/meta.json', encoding='utf-8'))
dst_root = BASE + '/extracted/data/locales/zh-Hans'
copied = []
for m in meta:
    i = m['i']; rel = m['name'].split('zh-Hans/', 1)[1]
    f = BASE + '/data/locale/out_%d.yml' % i
    if not os.path.exists(f):
        continue
    dst = os.path.join(dst_root, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    body = io.open(f, encoding='utf-8').read()
    io.open(dst, 'w', encoding='utf-8', newline='').write(body)
    copied.append(rel)
print('COPIED', len(copied))