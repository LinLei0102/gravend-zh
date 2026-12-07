import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["DEF reduces incoming physical damage by"] = "防御可将受到的物理伤害减少 "
d["reduces incoming physical damage by"] = "可将受到的物理伤害减少 "
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ok")
