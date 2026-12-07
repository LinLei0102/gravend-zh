import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Threshold":"门槛镇","Dreams":"梦境","Mirage":"幻景城",
 "Roger's Cat":"罗杰的猫","Roger's Dog":"罗杰的狗","Roger's Bird":"罗杰的鸟",
 "Shadow Knife":"暗影之刃","Acid Splash":"酸液飞溅","Explosive Cocktail":"爆炸鸡尾酒",
 "Tax Time":"税期","Soul Bomb":"灵魂炸弹","Preach":"布道","Coin Trap":"金币陷阱",
 "Surge":"涌动","Anti-Magic Bomb":"反魔炸弹","Ember":"余烬","Fireball":"火球","Meteor":"陨石",
 "Unmitigatable: {n}% Max HP + {m}% Current HP.": "无法减免：{n}% 最大生命 + {m}% 当前生命。",
 "Unmitigatable: {n}% Max HP + {m}% Current HP": "无法减免：{n}% 最大生命 + {m}% 当前生命",
 "Applies {x} for {n} seconds": "施加{x}，持续 {n} 秒",
 "Applies {x} for {n} second": "施加{x}，持续 {n} 秒",
 "Applies {x} for {n} seconds.": "施加{x}，持续 {n} 秒。",
 "Magic damage reduced by MDEF": "魔法伤害由魔防减免。",
 "Magic damage reduced by MDEF.": "魔法伤害由魔防减免。",
 "Magic damage reduced by your MDEF.": "魔法伤害由你的魔防减免。",
 "Physical damage reduced by your DEF.": "物理伤害由你的防御减免。",
 "Physical damage reduced by DEF.": "物理伤害由防御减免。",
 "Causes {x} for {n} second": "造成{x}，持续 {n} 秒",
 "Causes {x} for {n} seconds": "造成{x}，持续 {n} 秒",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
