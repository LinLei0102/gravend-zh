import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Show only equipable": "仅显示可装备",
 "Hide owned": "隐藏已拥有",
 "Need · {x}": "需要 · {x}", "Need: {n}": "需要：{n}", "Need:": "需要：", "Need": "需要",
 "Reduced by enemy DEF.": "受敌方防御减免。",
 "Guaranteed hits: {n}.": "必定命中：{n} 次。",
 "May chain into extra hits (RNG).": "可能追加额外命中（随机）。",
 "Damage uses normal attack formula + crit system (RNG).": "伤害使用普通攻击公式与暴击系统（随机）。",
 "Applies Judged ({n}s).": "施加审判（{n} 秒）。",
 "Grants Iron Guard ({n}s).": "获得铁卫（{n} 秒）。",
 "Iron Guard": "铁卫", "Judged": "审判",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
