import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Start Hunting": "开始狩猎", "Stop Hunting": "停止狩猎",
 "Trigger back-to-back fights": "触发连续战斗",
 "Back-to-back fights": "连续战斗",
 "Hunting": "狩猎", "Hunt": "狩猎",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
