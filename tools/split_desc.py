import io, json
BASE = r'D:/自制产物/Gravend 汉化'
rows = json.load(io.open(BASE + '/data/audit/desc_unique.json', encoding='utf-8'))
N = 8
size = (len(rows) + N - 1) // N
for c in range(N):
    part = rows[c*size:(c+1)*size]
    if part:
        json.dump([{'en': s} for s in part], io.open(BASE + '/data/audit/in_dsc%d.json' % c, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(c, len(part))