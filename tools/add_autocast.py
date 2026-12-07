import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Walking North…": "向北行走中…", "Walking North...": "向北行走中…",
 "Walking South…": "向南行走中…", "Walking East…": "向东行走中…",
 "Walking West…": "向西行走中…", "Walking Up…": "向上行走中…", "Walking Down…": "向下行走中…",
 "Auto-cast enabled": "自动施法已启用", "Auto-cast disabled": "自动施法已关闭",
 "Auto-cast": "自动施法",
 "Selected: {x}": "已选：{x}",
 "Not enough {x} available. Auto-cast will trigger once you have enough.": "{x}不足。数量足够后自动施法会触发。",
 "Unlock · {n} AP": "解锁 · {n} 行动点",
 "Unlock · 1 AP": "解锁 · 1 行动点",
 "Unlock": "解锁",
 "AP": "行动点", "XP": "经验",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
