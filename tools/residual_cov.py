import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
res = json.load(open(os.path.join(BASE,"data/residual.json"), encoding="utf-8"))
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dom_lines.json"), encoding="utf-8"))
d.update({k: v for k, v in lines.items() if k not in d})
def norm(s): return re.sub(r"\s+", " ", s).strip()
idx = {norm(k): v for k, v in d.items()}
hit = []; miss = []
for path, key, en in res:
    if not isinstance(en, str): miss.append((path, key, str(en)[:40])); continue
    n = norm(en)
    if n in idx or en.strip() in d: hit.append((path, key))
    else:
        # line-level: any line covered?
        parts = [p.strip() for p in en.split(chr(10)) if len(p.strip()) >= 8]
        if parts and all(norm(p) in idx for p in parts): hit.append((path, key))
        else: miss.append((path, key, en[:60]))
print("RESIDUAL", len(res), "COVERED", len(hit), "MISSED", len(miss))
print("MISS_SAMPLE", json.dumps(miss[:6], ensure_ascii=False)[:600])
