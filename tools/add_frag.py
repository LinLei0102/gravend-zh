import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({"Materials:": "材料：", "Current:": "当前：", "Circular March": "环形行军", "DQDs": "DQD",
          "Drops ": "掉落：", "Current Job,": "当前职业，", "If you want loot, you'll have to hunt them down yourself!": "想要战利品，就得自己去找它们。"})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
