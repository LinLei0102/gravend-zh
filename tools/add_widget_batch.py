import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Hide {x} Widget": "隐藏{x}组件",
 "Hide {x} Bar": "隐藏{x}栏",
 "Gear": "装备", "Abilities": "能力", "Quick Slots": "快捷槽", "Quick Slots Widget": "快捷槽组件",
 "Edit layout": "编辑布局", "Reset order": "重置顺序", "Done": "完成",
 "Use X (opens quantity picker)": "使用 X（打开数量选择器）",
 "Use Max (adds a Use Max button)": "使用最大（会新增一个「使用最大」按钮）",
 "Deterministic preview of your basic attack. Real combat also depends on hit chance, enemy traits, and spells.": "基础攻击的确定性预览。实战还会受命中率、敌人特性与法术影响。",
 "Enemy DEF (raw)": "敌方防御（原始）",
 "Enemy DEF (raw):": "敌方防御（原始）：",
 "Takes off DEF/10 → {n}": "抵扣 DEF/10 → {n}",
 "Enemy is your contract target": "敌人是你的契约目标",
 "BASE (STR × {n})": "基础（力量 × {n}）",
 "AFTER DEF": "防御抵扣后",
 "BONUSES": "加成",
 "{n}% chance": "{n}% 概率",
 "Job bonuses apply after armor. If damage is 0 after DEF, bonuses don't matter.": "职业加成在护甲之后结算。若防御抵扣后伤害为 0，加成不再生效。",
 "Damage Sandbox": "伤害沙盒",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
