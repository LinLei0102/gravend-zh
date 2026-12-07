import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Weapon": "武器", "Weapon.": "武器", "Weapons": "武器",
 "Shield.": "护盾", "Offhand": "副手", "Offhand.": "副手",
 "Ring": "戒指", "Amulet": "护符",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
