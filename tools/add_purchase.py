import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Purchased {n} {x} for {y}.": "购买了 {n} 个{x}，花费 {y}。",
 "Purchased {n} {x} for {y}": "购买了 {n} 个{x}，花费 {y}",
 "Sold {n} {x} for {y}.": "出售了 {n} 个{x}，获得 {y}。",
 "Sold {n} {x} for {y}": "出售了 {n} 个{x}，获得 {y}",
 "for {y}.": "花费 {y}。",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
