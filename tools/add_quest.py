import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Main Quest": "主线任务", "Side Quest": "支线任务", "Quest": "任务", "Quests": "任务",
 "Open the {x} and mark a quest as active to track it here and on the map.": "打开{x}，把任务标记为进行中，即可在此处和地图上追踪。",
 "Open the {x}": "打开{x}",
 "Open Quest Log": "打开任务日志",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
