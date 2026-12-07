import io, json, os
BASE = r'D:/自制产物/Gravend 汉化'
p = os.path.join(BASE, 'data/dom_dict2.json')
d = json.load(io.open(p, encoding='utf-8'))
added = 0
for i in (0, 1):
    for r in json.load(io.open(BASE + '/data/audit/out_lab%d.json' % i, encoding='utf-8')):
        en, zh = r.get('en', ''), (r.get('zh') or '').strip()
        if en and zh:
            if en not in d: added += 1
            d[en] = zh
json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('ADDED', added, 'TOTAL', len(d))