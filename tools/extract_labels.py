import io, re, glob, os, json
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
labels = re.findall(r'label: ([A-Z][A-Za-z0-9 ,\-\'()]{2,40})' + chr(10), s)
uniq = sorted(set(labels))
print('COUNT', len(uniq))
print(uniq[:80])
json.dump(uniq, io.open(BASE + '/data/audit/labels.json', 'w', encoding='utf-8'), ensure_ascii=False)