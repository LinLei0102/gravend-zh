import os, json, re, yaml
BASE = r"D:/自制产物/Gravend 汉化"
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
todo = json.load(open(os.path.join(BASE,"data/todo.json"), encoding="utf-8"))
tr = {}
for i in range(4):
    tr.update({int(k): v for k, v in json.load(open(os.path.join(BASE, "data/tr_%d.json" % i), encoding="utf-8")).items()})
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
cache = {}; newf = 0
for i, t in enumerate(todo):
    if i not in tr: continue
    p = t["path"]
    if p not in cache:
        fp = os.path.join(ZH, p.replace("/", os.sep))
        if os.path.exists(fp):
            cache[p] = yaml.safe_load(open(fp, encoding="utf-8")) or {}
        else:
            ep = os.path.join(BASE, 'extracted/data', p.replace('/', os.sep))
            cache[p] = (yaml.safe_load(open(ep, encoding='utf-8')) or {}) if os.path.exists(ep) else {}; newf += 1
    cache[p] = setrec(cache[p], parts_of(t["key"]), tr[i])
for p, obj in cache.items():
    fp = os.path.join(ZH, p.replace("/", os.sep))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False, width=100000))
print("FILES", len(cache), "NEW", newf)
