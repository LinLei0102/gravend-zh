import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
seen, out = set(), []
for m in re.finditer(r'logTemplate:"((?:[^"\\]|\\.){5,300})"', s):
    v = m.group(1)
    if v in d or v in seen or not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append(v)
for i in range(70, 76):
    print(i, "|", out[i])
print("---CHINESE_FROM", next(i for i,v in enumerate(out) if re.search(r'[\u4e00-\u9fff]', v)))
