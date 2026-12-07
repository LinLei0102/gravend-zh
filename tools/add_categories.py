import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "MATERIAL": "材料", "WEAPON": "武器", "ARMOR": "护甲", "CONSUMABLE": "消耗品",
 "TOOL": "工具", "KEY": "钥匙", "MISC": "杂项", "SCROLL": "卷轴", "TRINKET": "饰品",
 "Material": "材料", "Consumable": "消耗品", "Tool": "工具", "Key": "钥匙", "Misc": "杂项",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
