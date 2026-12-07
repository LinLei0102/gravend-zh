import io, re, glob, os, json
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
def has_cjk(t):
    return any(0x4e00 <= ord(c) <= 0x9fff for c in t)
# 单行 description: 与块标量 description: > / | 两种
single = re.findall(r'^\s{0,6}description: ([^\n|>][^\n]{3,400})$', s, re.M)
multi = re.findall(r'^\s{0,6}description: [|>]\n((?:\s{2,}[^\n]+\n)+)', s, re.M)
texts = set()
for t in single:
    v = t.strip().strip(chr(39) + chr(34))
    if v and not has_cjk(v) and re.search('[A-Za-z]{3,}', v): texts.add(v)
for blk in multi:
    v = ' '.join(x.strip() for x in blk.strip().split(chr(10)))
    if v and not has_cjk(v) and re.search('[A-Za-z]{3,}', v): texts.add(v)
uniq = sorted(texts)
print('UNIQUE_DESC', len(uniq), 'SINGLE', len(single), 'MULTI', len(multi))
json.dump(uniq, io.open(BASE + '/data/audit/desc_unique.json', 'w', encoding='utf-8'), ensure_ascii=False)
for i in range(0, 3): print(uniq[i][:120])