import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "On cooldown: {n} ticks remaining.": "冷却中：剩余 {n} tick。",
 "On cooldown: {n} ticks remaining": "冷却中：剩余 {n} tick",
 "On cooldown: {n} tick remaining.": "冷却中：剩余 {n} tick。",
 "On cooldown: {n} seconds remaining.": "冷却中：剩余 {n} 秒。",
 "On cooldown: {n} seconds remaining": "冷却中：剩余 {n} 秒",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
