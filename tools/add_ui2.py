import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Wild": "野生", "Needs items": "需要材料", "Need items": "需要材料",
 "You have {n}": "你有 {n}", "You have": "你有", "You have 0": "你有 0",
 "Cooldown": "冷却", "Cooldown:": "冷却：", "Effect": "效果", "Effect:": "效果：",
 "Effects": "效果", "Effects:": "效果：", "Location:": "地点：", "Item:": "物品：",
 "Quest:": "任务：", "Name:": "名称：", "Time:": "时间：", "Cost:": "花费：",
})
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
