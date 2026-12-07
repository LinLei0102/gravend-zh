import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "vs": "对比", "VS": "对比", "Vs": "对比", "vs.": "对比", "versus": "对比",
 "weapon": "武器", "shield": "护盾", "head": "头部", "body": "躯干", "legs": "腿部",
 "accessory": "饰品", "consumable": "消耗品", "material": "材料", "tool": "工具",
 "monk": "武僧", "knight": "骑士", "wanderer": "旅者", "thief": "盗贼", "chef": "厨师",
 "chemist": "化学家", "wizard": "巫师", "priest": "祭司", "paladin": "圣骑士",
 "berserker": "狂战士", "bard": "吟游诗人", "angler": "钓客", "forester": "林务员",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
