import os, json, re, collections
BASE = r"D:/自制产物/Gravend 汉化"
todo = json.load(open(os.path.join(BASE,"data/todo.json"), encoding="utf-8"))
tr = {}
import glob
for fp in sorted(glob.glob(os.path.join(BASE,"work/tr_*.json"))):
    for k, v in json.load(open(fp, encoding="utf-8")).items():
        tr[int(k)] = v
IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_.:]*$")
CJK = re.compile(r"[\u4e00-\u9fff]")
pairs = collections.defaultdict(list)
for i, t in enumerate(todo):
    if i not in tr: continue
    en, zh = t["en"], tr[i]
    if not en.strip() or en.strip() == zh.strip(): continue
    if IDENT.match(en.strip()) and not CJK.search(en): continue
    if len(en.strip()) < 3: continue
    if not CJK.search(zh): continue
    pairs[en.strip()].append(zh.strip())
d = {}
conflict = 0
for en, zhs in pairs.items():
    c = collections.Counter(zhs)
    if len(c) > 1: conflict += 1
    d[en] = c.most_common(1)[0][0]
print("DICT_ENTRIES", len(d), "CONFLICTS", conflict)
print("CHARS", sum(len(k)+len(v) for k, v in d.items()))
json.dump(d, open(os.path.join(BASE,"data/dom_dict.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
for k in list(d)[:6]: print("  ", repr(k[:60]), "->", d[k][:40])
