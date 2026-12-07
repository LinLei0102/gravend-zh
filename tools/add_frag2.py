import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Spells available for": "可使用法术的职业：",
 "Spells available for ": "可使用法术的职业：",
 "Formula:": "公式：", "Formula: ": "公式：",
 "Auto-cast is off.": "自动施法已关闭。",
 "Auto-cast: {x} ▸": "自动施法：{x} ▸",
 "Auto-cast: {x} ": "自动施法：{x} ",
 "DMG += STA × 10": "伤害 += 耐力 × 10",
 "Off ▸": "关 ▸", "On ▸": "开 ▸",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
