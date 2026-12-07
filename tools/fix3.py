import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
fix = json.load(open(os.path.join(BASE, "data/audit/fix3.json"), encoding="utf-8"))
d.update(fix)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
