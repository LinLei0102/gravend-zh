import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "You take {n} damage!": "你受到了 {n} 点伤害！",
 "You take {n} damage.": "你受到了 {n} 点伤害。",
 "You deal {n} damage!": "你造成了 {n} 点伤害！",
 "You deal {n} damage.": "你造成了 {n} 点伤害。",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
