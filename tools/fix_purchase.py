import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Purchased {n} {x} for {y}."] = "购买了 {x} ×{n}，花费 {y}。"
d["Purchased {n} {x} for {y}"] = "购买了 {x} ×{n}，花费 {y}"
d["Sold {n} {x} for {y}."] = "出售了 {x} ×{n}，获得 {y}。"
d["Sold {n} {x} for {y}"] = "出售了 {x} ×{n}，获得 {y}"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ok")
