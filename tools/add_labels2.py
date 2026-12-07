import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Fuel: {n}": "燃料：{n}", "Fuel:": "燃料：",
 "(Owned: {n})": "（已拥有：{n}）", "(Owned:": "（已拥有：",
 ", Current: {x}": "，当前：{x}", ",Current: {x}": "，当前：{x}",
 "Current: {x}": "当前：{x}",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
