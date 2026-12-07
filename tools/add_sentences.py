import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
"Slimes": "史莱姆", "Slime.": "史莱姆。",
"(Owned: ": "（已拥有：", "(Owned:": "（已拥有：", "(Owned：": "（已拥有：",
"Each 10 DEF reduces incoming physical damage by 1": "每 10 点防御可将受到的物理伤害减少 1",
"Each 10 DEF reduces incoming physical damage by 1.": "每 10 点防御可将受到的物理伤害减少 1。",
"Evasion gives a chance to dodge physical enemy attacks.": "闪避提供躲开敌人物理攻击的机会。",
"Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely.": "闪避越高、敌人攻击越慢、敌人越弱（低层级），越容易躲开。",
"Stronger (high-tier) enemies are much harder to dodge, and dodge chance is always between 5% and 95%.": "更强（高层级）的敌人要难躲得多，而闪避率始终在 5% 到 95% 之间。",
"Note:": "注意：", "**Note:**": "**注意：**",
"Some attacks are Accurate and cannot be dodged. In Hoard encounters, EVA is far less effective, so expect to be hit more often.": "部分攻击是「精准」的，无法闪避。在囤积遭遇中，闪避的效果会大幅下降，准备好挨打。",
"Magic evasion gives a chance to avoid spells and other magical attacks.": "魔法闪避提供躲开法术与其它魔法攻击的机会。",
"It follows the same rules as regular evasion: higher MEVA helps more against slower, weaker enemies, and less against fast, high-tier foes.": "它与普通闪避遵循相同规则：魔法闪避越高，对付较慢、较弱的敌人越有效，对付高速高层级敌人则越差。",
"Dodge chance is always between 5% and 95%.": "闪避率始终在 5% 到 95% 之间。",
"Some spells are effectively unavoidable. In Hoard encounters, MEVA is far less effective, so magical attacks will land more often.": "部分法术实际上无法躲开。在囤积遭遇中，魔法闪避的效果会大幅下降，魔法攻击更容易命中。",
}
for k, v in add.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
