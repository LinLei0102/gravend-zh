import os, re, json, yaml
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE, "extracted/data")
ZH = os.path.join(EN, "locales/zh-Hans")
rows = []
for line in open(os.path.join(BASE, "data/todo.tsv"), encoding="utf-8"):
    parts = line.rstrip(chr(10)).split(chr(9))
    if len(parts) >= 4: rows.append(parts[:4])
tr = {}
for i in range(4):
    tr.update({int(k): v for k, v in json.load(open(os.path.join(BASE, "data/tr_%d.json" % i), encoding="utf-8")).items()})
print("ROWS", len(rows), "TR", len(tr))
def parts_of(key): return re.findall(r"[^.\[\]]+|\[\d+\]", key)
def setrec(node, parts, val):
    if not parts: return val
    p = parts[0]
    if p.startswith("["):
        idx = int(p[1:-1])
        if not isinstance(node, list): node = []
        while len(node) <= idx: node.append(None)
        node[idx] = setrec(node[idx], parts[1:], val); return node
    if not isinstance(node, dict): node = {}
    node[p] = setrec(node.get(p), parts[1:], val); return node
cache = {}; created = 0
for idx, path, key, en in rows:
    i = int(idx)
    if i not in tr: continue
    if path not in cache:
        zp = os.path.join(ZH, path.replace("/", os.sep))
        if os.path.exists(zp):
            cache[path] = yaml.safe_load(open(zp, encoding="utf-8")) or {}
        else:
            ep = os.path.join(EN, path.replace("/", os.sep))
            cache[path] = (yaml.safe_load(open(ep, encoding="utf-8")) or {}) if os.path.exists(ep) else {}
            created += 1
    cache[path] = setrec(cache[path], parts_of(key), tr[i])
for path, obj in cache.items():
    zp = os.path.join(ZH, path.replace("/", os.sep))
    os.makedirs(os.path.dirname(zp), exist_ok=True)
    open(zp, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False, width=100000))
print("APPLIED_FILES", len(cache), "CREATED_FROM_EN", created)
