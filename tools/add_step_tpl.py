import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["{n} Steps Remaining"] = "剩余 {n} 步"
d["{n} steps remaining"] = "剩余 {n} 步"
d["Next (Step {a} of {b})"] = "下一步（第 {a} 步，共 {b} 步）"
d["Next Step"] = "下一步"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
