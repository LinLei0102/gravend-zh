import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
para = "When auto-casting is enabled, you will automatically cast the equipped spell whenever you attack. You can disable auto-casting to preserve Fuel."
d[para] = "启用自动施法后，你每次攻击都会自动施放已装备的法术。关闭自动施法可保留燃料。"
d.update({
 "Spell damage bypasses enemy": "法术伤害无视敌方的",
 "Spell damage bypasses enemy ": "法术伤害无视敌方的",
 "From Slime": "来自史莱姆",
 "From Slime.": "来自史莱姆。",
 "Fuel": "燃料", "Fuel:": "燃料：",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
