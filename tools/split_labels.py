import io, json
BASE = r'D:/自制产物/Gravend 汉化'
labels = json.load(io.open(BASE + '/data/audit/labels.json', encoding='utf-8'))
half = (len(labels) + 1) // 2
for i in range(2):
    part = labels[i*half:(i+1)*half]
    json.dump([{'en': s} for s in part], io.open(BASE + '/data/audit/in_lab%d.json' % i, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(i, len(part))