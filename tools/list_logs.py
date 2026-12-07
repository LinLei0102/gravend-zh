import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
seen, out = set(), []
for m in re.finditer(r'logTemplate:"((?:[^"\\]|\\.){5,300})"', s):
    v = m.group(1)
    if v in d or v in seen: continue
    if not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append(v)
print("MISSING_LOGS", len(out))
for i, v in enumerate(out[:75]):
    print(i, "|", v)
