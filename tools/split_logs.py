import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
names = sorted({e["name"] for e in o["enemies"]}, key=len, reverse=True)
seen, out = set(), []
for m in re.finditer(r'logTemplate:"((?:[^"\\]|\\.){5,300})"', s):
    v = m.group(1)
    if v in d or v in seen: continue
    if not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append(v)
pred, unmatched = {}, []
for v in out:
    hit = None
    for n in names:
        if v.startswith(n + " "):
            hit = (n, v[len(n)+1:]); break
    if hit: pred.setdefault(hit[1], set()).add(hit[0])
    else: unmatched.append(v)
print("LOGS", len(out), "PREDICATES", len(pred), "UNMATCHED", len(unmatched))
ps = sorted(pred.items(), key=lambda kv: -len(kv[1]))
for i, (k, subs) in enumerate(ps[:60]):
    print(i, "|", k[:110])
