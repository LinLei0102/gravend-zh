import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
for k, v in {"赋予: {x}": "赋予：{x}", "属性: {x}": "属性：{x}", "赋予：{x}": "赋予：{x}", "属性：{x}": "属性：{x}"}.items():
    d[k] = v
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))