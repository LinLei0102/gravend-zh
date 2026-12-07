import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict.json"), encoding="utf-8"))
exact = dict(d)
line = {}
for en, zh in d.items():
    if chr(10) not in en: continue
    el = en.split(chr(10)); zl = zh.split(chr(10))
    if len(el) != len(zl): continue
    for a, b in zip(el, zl):
        a = a.strip(); b = b.strip()
        if len(a) >= 8 and b and re.search(r"[A-Za-z]{3,}", a) and not re.search(r"[\u4e00-\u9fff]", a):
            if a not in exact: line[a] = b
print("EXACT", len(exact), "LINE", len(line))
json.dump(exact, open(os.path.join(BASE,"data/dom_dict2.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(line, open(os.path.join(BASE,"data/dom_lines.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
