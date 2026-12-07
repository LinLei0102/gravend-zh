import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Cooldown: {n} ticks.": "冷却：{n} tick。",
 "Cooldown: {n} ticks": "冷却：{n} tick",
 "Cooldown: {n} seconds.": "冷却：{n} 秒。",
 "Cooldown: {n} seconds": "冷却：{n} 秒",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
