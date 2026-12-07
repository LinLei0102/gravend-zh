import io, re, glob, os, json
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
pat = re.compile('"(src/data/locales/(en|zh-Hans)/[^"]+[.]yml)":`([^`]*)`', re.S)
blocks = pat.findall(s)
en = {n: b for loc, n, b in blocks if loc == 'en'}
zh = {n: b for loc, n, b in blocks if loc == 'zh-Hans'}
print('EN_FILES', len(en), 'ZH_FILES', len(zh))
missing = [n for n in en if n.replace('/en/', '/zh-Hans/') not in zh]
print('ZH_MISSING_FILES', len(missing))
for m in missing[:15]: print('  ', m)
json.dump({'en': en, 'zh': zh}, io.open(BASE + '/data/audit/locale_pairs.json', 'w', encoding='utf-8'), ensure_ascii=False)