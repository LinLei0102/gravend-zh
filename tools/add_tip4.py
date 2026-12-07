import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Selected:": "已选：",
 "Damage: {n}": "伤害：{n}",
 "Formula: {x}": "公式：{x}",
 "Spell damage bypasses enemy DEF.": "法术伤害无视敌方防御。",
 "Spell damage bypasses enemy DEF": "法术伤害无视敌方防御",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
