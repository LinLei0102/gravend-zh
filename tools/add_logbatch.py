import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "OVERLAY: CLEARED": "叠加：已清除", "OVERLAY: STEPS": "叠加：步数", "OVERLAY: OFF": "叠加：关闭",
 "OVERLAY: {x}": "叠加：{x}",
 "Drop: {n}%": "掉落：{n}%", "Drops: {x}": "掉落：{x}", "Drops:": "掉落：", "Drop:": "掉落：",
 "Speed: {n}s": "速度：{n}秒", "Speed:": "速度：",
 "You found {n} gold!": "你找到了 {n} 金币！",
 "You gained {n} AP.": "你获得了 {n} 行动点。",
 "You took {n} damage!": "你受到了 {n} 点伤害！",
 "You found: {x}": "你发现了：{x}",
 "Clear Log": "清空日志", "Inventory": "物品栏", "System": "系统",
 "Physical": "物理", "Status": "状态", "Magic": "魔法",
 "[Physical×{n}]": "[物理×{n}]", "[Status×{n}]": "[状态×{n}]", "[Magic×{n}]": "[魔法×{n}]",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
