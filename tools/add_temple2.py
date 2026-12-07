import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Upgrading this temple by {x} makes each {y} (boosting your prestige multiplier).": "通过{x}升级这座神殿，会让每座{y}（提升你的威望倍率）。",
 "Upgrading this temple by {x} makes each {y} (boosting your prestige multiplier)": "通过{x}升级这座神殿，会让每座{y}（提升你的威望倍率）",
 "(need": "（还需",
 "more)": "）",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
