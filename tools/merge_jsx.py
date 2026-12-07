import json, os, glob, re
BASE = r"D:/自制产物/Gravend 汉化"
CJK = re.compile(r"[\u4e00-\u9fff]")
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
added = skipped = 0
for fp in sorted(glob.glob(os.path.join(BASE, "work2/out_*.json"))):
    try:
        m = json.load(open(fp, encoding="utf-8"))
    except Exception as e:
        print("BAD", fp, e); continue
    for en, zh in m.items():
        if not isinstance(zh, str) or not zh.strip(): skipped += 1; continue
        if not CJK.search(zh): skipped += 1; continue
        if en.strip() and en not in d:
            d[en] = zh.strip(); added += 1
print("ADDED", added, "SKIPPED", skipped, "TOTAL", len(d))
json.dump(d, open(os.path.join(BASE,"data/dom_dict2.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
