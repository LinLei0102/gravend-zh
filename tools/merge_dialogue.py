import os, json, re, yaml, glob
BASE = r"D:/自制产物/Gravend 汉化"
todo = json.load(open(os.path.join(BASE,"data/todo.json"), encoding="utf-8"))
tr = {}
files = sorted(glob.glob(os.path.join(BASE, "work/tr_*.json")))
for fp in files:
    try:
        d = json.load(open(fp, encoding="utf-8"))
    except Exception as e:
        print("BAD_JSON", fp, e); continue
    for k, v in d.items():
        tr[int(k)] = v
print("FILES", len(files), "TRANSLATED", len(tr), "OF", len(todo))
missing = [i for i in range(len(todo)) if i not in tr]
print("UNTRANSLATED", len(missing), missing[:15])

def parts_of(key):
    return re.findall(r"[^.\[\]]+|\[\d+\]", key)
def setrec(node, parts, val):
    if not parts: return val
    p = parts[0]
    if p.startswith("["):
        idx = int(p[1:-1])
        if not isinstance(node, list): node = []
        while len(node) <= idx: node.append(None)
        node[idx] = setrec(node[idx], parts[1:], val)
        return node
    if not isinstance(node, dict): node = {}
    node[p] = setrec(node.get(p), parts[1:], val)
    return node

ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
cache = {}; newf = 0; skip_id = 0
for i, t in enumerate(todo):
    if i not in tr: continue
    v = tr[i]
    en = t["en"]
    if v.strip() == en.strip() and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.:]*", en.strip() or "x"):
        skip_id += 1
        continue
    p = t["path"]
    if p not in cache:
        fp = os.path.join(ZH, p.replace("/", os.sep))
        if os.path.exists(fp):
            cache[p] = yaml.safe_load(open(fp, encoding="utf-8")) or {}
        else:
            ep = os.path.join(BASE, 'extracted/data', p.replace('/', os.sep))
            cache[p] = (yaml.safe_load(open(ep, encoding='utf-8')) or {}) if os.path.exists(ep) else {}; newf += 1
    cache[p] = setrec(cache[p], parts_of(t["key"]), v)
for p, obj in cache.items():
    fp = os.path.join(ZH, p.replace("/", os.sep))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False, width=100000))
print("FILES_WRITTEN", len(cache), "NEW", newf, "SKIPPED_IDENTICAL_IDS", skip_id)
