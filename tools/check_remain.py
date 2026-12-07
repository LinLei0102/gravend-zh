import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\bname:"((?:[^"\\]|\\.){3,120})"')
seen, out = set(), []
for m in pat.finditer(s):
    v = m.group(1)
    if v in d or v in seen: continue
    if re.search(r'[\u4e00-\u9fff]', v) or not re.search(r'[A-Za-z]{3,}', v): continue
    seen.add(v); out.append(v)
disp = [v for v in out if " " in v or v[0].isupper()]
ids  = [v for v in out if not (" " in v or v[0].isupper())]
print("REMAIN", len(out), "DISPLAY_LIKE", len(disp), "IDENTIFIERS", len(ids))
for v in disp[:20]: print("  D |", v)
for v in ids[:10]: print("  I |", v)
