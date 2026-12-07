import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
removed = []
for k in list(d):
    names = re.findall(r"\{([A-Za-z0-9_]+)\}", k)
    if not names: continue
    lit = re.sub(r"\{[A-Za-z0-9_]+\}", "", k).strip()
    if len(lit) <= 1 or (lit in {"m","s","x","%","h","hr","min","kg","g","l"}):
        removed.append(k); del d[k]
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("REMOVED", len(removed), removed[:10])
