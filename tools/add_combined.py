import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Evasion gives a chance to dodge physical enemy attacks. Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely."] = "闪避提供躲开敌人物理攻击的机会。闪避越高、敌人攻击越慢、敌人越弱（低层级），越容易躲开。"
d["Magic evasion gives a chance to avoid spells and other magical attacks. It follows the same rules as regular evasion: higher MEVA helps more against slower, weaker enemies, and less against fast, high-tier foes."] = "魔法闪避提供躲开法术与其它魔法攻击的机会。它与普通闪避遵循相同规则：魔法闪避越高，对付较慢、较弱的敌人越有效，对付高速高层级敌人则越差。"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
