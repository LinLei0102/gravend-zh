import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({"Slime": "史莱姆", "Spore": "孢子", "Mycelium": "菌丝", "Lurker": "潜伏者", "Golem": "魔像"})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
