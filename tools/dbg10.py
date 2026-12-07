import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
res = json.load(open(os.path.join(BASE,"data/residual.json"), encoding="utf-8"))
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dom_lines.json"), encoding="utf-8"))
for k, v in lines.items(): d.setdefault(k, v)
def norm(s): return re.sub(r"\s+", " ", s).strip()
idx = {norm(k) for k in d}
tests = [r for r in res if "charged capacitor" in str(r[2])][:3]
for t in tests:
    en = t[2]
    print("EN", repr(en[:90]))
    print("  exact?", en.strip() in d, "norm?", norm(en) in idx)
miss_exact = sum(1 for path,key,en in res if isinstance(en,str) and en.strip() not in d)
print("MISS_EXACT_TOTAL", miss_exact, "OF", len(res))
