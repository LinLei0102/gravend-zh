import io, json, os, glob
BASE = r'D:/自制产物/Gravend 汉化'
p = os.path.join(BASE, 'data/dom_dict2.json')
d = json.load(io.open(p, encoding='utf-8'))
n = 0
for f in glob.glob(BASE + '/data/audit/out_dsc*.json'):
    for r in json.load(io.open(f, encoding='utf-8')):
        en, zh = r.get('en', ''), (r.get('zh') or '').strip()
        if en and zh and d.get(en) != zh:
            d[en] = zh; n += 1
json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('DICT_UPDATED', n, 'TOTAL', len(d))