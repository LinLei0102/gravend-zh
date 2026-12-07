import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
"Lurker HP": "潜伏者生命", "Your HP": "你的生命", "Enemy Timer": "敌方计时", "Your Timer": "你的计时",
"Enemy Hit Chance": "敌方命中率", "Your Attack Chance": "你的命中率", "Enemy Attacks": "敌方攻击",
"Physical": "物理", "Magic": "魔法", "Hit": "命中", "Crit": "暴击", "Crit Mult": "暴击倍率",
"Damage:": "伤害：", "Crit:": "暴击：", "Spells: Off": "法术：关", "Spells: On": "法术：开",
"Auto-cast off": "自动施法：关", "Auto-cast on": "自动施法：开", "Auto-cast is off": "自动施法已关闭",
"Preview:": "预览：", "Cost:": "消耗：", "Available:": "可用：",
"Empty · assign from Inventory": "空 · 从物品栏指派",
"No effects on enemy.": "敌方没有效果。", "No temporary negative effects.": "没有临时负面效果。",
"Pause": "暂停", "Resume": "继续", "Continue after fights": "战斗后继续",
"Use the compass to travel": "用罗盘前进",
"Activity": "动态", "Filter": "筛选", "All": "全部", "Show timestamps": "显示时间戳",
"Clear Log": "清空日志", "Last Combat": "上一场战斗", "Recent Activity": "最近动态", "Clear": "清除",
"Location": "地点", "Overlay: Tier": "叠加层：层级", "Art": "美术",
"Active Quest": "当前任务", "Quest Log": "任务日志", "Quests": "任务",
"Tutorial": "教程", "Active": "进行中", "Next step:": "下一步：",
"Splinter Defense": "碎片防御",
"Next step": "下一步", "Close": "关闭", "Equip": "装备", "Use": "使用", "Drop": "丢弃",
"Enemy": "敌方", "You": "你", "Status": "状态", "Statuses": "状态",
}
for k, v in add.items(): d[k] = v
# 大写变体（有些标签在 JS 里就是全大写）
for k in list(add):
    d.setdefault(k.upper(), add[k])
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
