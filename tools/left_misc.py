import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\b(passiveDescription|title|hint|label|effect):"((?:[^"\\]|\\.){3,300})"')
seen, out = set(), []
for m in pat.finditer(s):
    f, v = m.group(1), m.group(2)
    if v in d or v in seen: continue
    if re.search(r'[\u4e00-\u9fff]', v) or not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append((f, v))
print("LEFT", len(out))
for i, (f, v) in enumerate(out):
    print(i, f, "|", v[:130])
