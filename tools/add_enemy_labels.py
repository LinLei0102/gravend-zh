import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
"Encounter Chance:": "遭遇概率：", "Coords:": "坐标：", "Drop:": "掉落：", "Drops": "掉落",
"Attacks": "攻击", "Rewards on Victory": "胜利奖励", "Gold:": "金币：", "XP:": "经验值：",
"Preview (Estimated)": "预览（估算）",
"Avg hit (incl. job bonuses):": "平均命中（含职业加成）：",
"Raw DPS (vs HP):": "原始 DPS（对生命）：",
"Estimated time to kill:": "预计击杀时间：",
"You keep all gear, memories (XP), and abilities.": "你保留所有装备、记忆（经验值）与能力。",
"HP": "生命", "MP": "魔力", "DEF": "防御", "MDEF": "魔法防御", "EVA": "闪避", "MEVA": "魔法闪避",
"For sale": "出售中", "Owned": "已拥有", "Locked": "已锁定", "Unlocked": "已解锁",
}
for k, v in add.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
