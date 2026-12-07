import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\bdescription:"((?:[^"\\]|\\.){3,400})"')
seen, out = set(), []
for m in pat.finditer(s):
    v = m.group(1)
    if v in d or v in seen: continue
    if re.search(r'[\u4e00-\u9fff]', v) or not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append(v)
formula = [v for v in out if re.match(r'^(Applies|Causes|Unmitigatable)', v)]
real = [v for v in out if not re.match(r'^(Applies|Causes|Unmitigatable)', v)]
print("REMAIN", len(out), "FORMULA", len(formula), "REAL", len(real))
for i, v in enumerate(real[:70]):
    print(i, "|", v[:140])
