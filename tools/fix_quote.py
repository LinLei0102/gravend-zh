import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
fix = json.load(open(os.path.join(BASE, "data/audit/fix_quote.json"), encoding="utf-8"))
n = 0
for k, v in fix.items():
    if k in d:
        d[k] = v; n += 1
    else:
        print("MISS", k[:40])
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("FIXED", n, "TOTAL", len(d))
