import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
# 记录需要数字捕获的模板（单位紧邻占位符）
units = {}
for k in list(d):
    for m in re.finditer(r"\{([A-Za-z0-9_]+)\}([mshd])(?![A-Za-z])", k):
        units[k] = True
json.dump(sorted(units), open(os.path.join(BASE,"data/numeric_tpl.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("NUMERIC_TPLS", len(units), list(units)[:6])
