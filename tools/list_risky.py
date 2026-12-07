import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
risky = []
for k in d:
    names = re.findall(r"\{([A-Za-z0-9_]+)\}", k)
    if not names: continue
    lit = re.sub(r"\{[A-Za-z0-9_]+\}", "", k)
    if len(lit.strip()) <= 2: risky.append((k, d[k]))
print("RISKY", len(risky))
for k, v in risky[:40]: print(repr(k), "->", repr(v))
