import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
"HP is your current health. Max HP = STA × 20.": "生命值是你当前的健康值。最大生命 = 耐力 × 20。",
"MP is used for special abilities. Max MP = MAG × 4.": "魔力值用于特殊能力。最大魔力 = 魔力属性 × 4。",
"Each 10 DEF reduces incoming physical damage by 1.": "每 10 点防御可将受到的物理伤害减少 1。",
"Stamina increases your max HP.": "耐力提升你的最大生命。",
"Magic affects your MP and magical effectiveness.": "魔力影响你的魔力值与法术效果。",
"Strength increases physical attack damage.": "力量提升物理攻击伤害。",
"Agility determines attack speed, accuracy, and thieving chances.": "敏捷决定攻击速度、命中率与偷窃成功率。",
"Magic defense reduces magical damage.": "魔法防御减少受到的魔法伤害。",
"Auto-cast: {x}": "自动施法：{x}",
"Spells available for {job}": "{job}可用的法术",
}
eva = ("Evasion gives a chance to dodge physical enemy attacks. Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely. "
       "Stronger (high-tier) enemies are much harder to dodge, and dodge chance is always between 5% and 95%.  "
       "**Note:** Some attacks are Accurate and cannot be dodged. In Hoard encounters, EVA is far less effective, so expect to be hit more often.")
d[("Evasion gives a chance to dodge physical enemy attacks. Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely. "
   "Stronger (high-tier) enemies are much harder to dodge, and dodge chance is always between 5% and 95%.  "
   "**Note:** Some attacks are Accurate and cannot be dodged. In Hoard encounters, EVA is far less effective, so expect to be hit more often.")] = (
   "闪避提供躲开敌人物理攻击的机会。闪避越高、敌人攻击越慢、敌人越弱（低层级），越容易躲开。"
   "更强（高层级）的敌人要难躲得多，闪避率始终在 5% 到 95% 之间。  "
   "**注意：** 部分攻击是「精准」的，无法闪避。在囤积遭遇中，闪避的效果会大幅下降，准备好挨打。")
for k, v in add.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
