import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "This area must be cleansed before you can build here.": "此区域必须先净化，才能在此建造。",
 "You must have a Construction job to build structures.": "需要「建筑」职业才能建造建筑。",
 "This area must be cleansed before you can build here": "此区域必须先净化，才能在此建造",
 "You must have a Construction job to build structures": "需要「建筑」职业才能建造建筑",
 "ARRIVED": "已抵达", "Arrived": "已抵达",
 "Construction": "建筑",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
