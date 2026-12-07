import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Cleansed": "已净化", "Uncleansed": "未净化",
 "The corruption in {x} recedes...": "{x}的腐化正在消退……",
 "The corruption in {x} recedes…": "{x}的腐化正在消退……",
 "The corruption in {x} recedes.": "{x}的腐化正在消退。",
 "Hunt mode ended: this tile is now cleansed.": "狩猎结束：该地块现已净化。",
 "Hunt made ended: this tile is now cleansed.": "狩猎结束：该地块现已净化。",
 "This tile is now cleansed.": "该地块现已净化。",
 "Hunt mode ended": "狩猎结束",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
