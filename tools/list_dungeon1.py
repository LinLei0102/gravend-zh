import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'"((?:[^"\\]|\\.){10,220})"')
seen, out = set(), []
for m in pat.finditer(s):
    v = m.group(1)
    if v in d or v in seen: continue
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if not re.match(r'^(You|Your|No |There|The )', v): continue
    if not re.search(r'[a-z] [a-z]', v): continue
    if re.search(r'(className|px-|flex|\bdiv\b|=>|function)', v): continue
    seen.add(v); out.append(v)
json.dump(out, open(os.path.join(BASE,"data/dungeon_lines.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(out))
for i, v in enumerate(out[:110]):
    print(i, "|", v[:160])
