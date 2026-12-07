import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'"((?:[^"\\]|\\.){10,220})"')
seen, out = set(), []
for m in pat.finditer(s):
    v = m.group(1)
    if v in d or v in seen: continue
    if "{" not in v: continue
    if not re.search(r'\{(enemyName|damage|damageCompact|spell|job|name|status|target)\}', v): continue
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if not re.search(r'[A-Z]{1}[a-z]{2,}', v): continue
    seen.add(v); out.append(v)
print("MISSING_PLACEHOLDER_LINES", len(out))
for i, v in enumerate(out[:80]):
    print(i, "|", v[:150])
