import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Hide from quick equip panel": "在快捷装备面板中隐藏",
 "Worn": "当前", "This": "此件", "Change": "变化",
 "Estimated damage: {n}": "预计伤害：{n}",
 "Estimated damage:": "预计伤害：",
 "Ignores enemy DEF.": "无视敌方防御。",
 "Ignores enemy DEF": "无视敌方防御",
 "Applies Armor Break ({n}s).": "施加破甲（{n} 秒）。",
 "Applies Armor Break ({n}s)": "施加破甲（{n} 秒）",
 "Granted by gear.": "由装备赋予。",
 "Granted by gear": "由装备赋予",
 "{n} ticks.": "{n} tick。",
 "{n} ticks": "{n} tick",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
