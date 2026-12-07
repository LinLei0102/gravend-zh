import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
want = {
 "Open Quick Slots Widget": "打开快捷槽组件",
 "Open Gear Widget": "打开装备组件",
 "Open Abilities Widget": "打开能力组件",
 "Open Standalone Bar": "打开独立能力栏",
 "Open Inventory Widget": "打开物品栏组件",
 "Open Quests Widget": "打开任务组件",
 "Open Map Widget": "打开地图组件",
 "Hide Inventory Widget": "隐藏物品栏组件",
 "Hide Quests Widget": "隐藏任务组件",
 "Hide Map Widget": "隐藏地图组件",
}
for k, v in want.items():
    old = d.get(k)
    d[k] = v
    print(("NEW " if old is None else "UPD "), k, "->", v, ("(old: %s)" % old) if old else "")
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
