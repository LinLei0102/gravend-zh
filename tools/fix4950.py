import json, io, os
BASE = r'D:/自制产物/Gravend 汉化'
p = os.path.join(BASE, 'data/dom_dict2.json')
d = json.load(io.open(p, encoding='utf-8'))
for f in ['fix49.json','fix50.json']:
    d.update(json.load(io.open(os.path.join(BASE,'data/audit',f), encoding='utf-8')))
json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('TOTAL', len(d))
