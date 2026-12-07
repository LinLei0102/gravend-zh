import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
print("BEFORE:", [k for k in d if k.startswith("You dodge")][:5])
d.update({
 "You dodge {x}!": "你闪避了{x}！",
 "You dodge {x}.": "你闪避了{x}。",
 "You dodge the {x}!": "你闪避了{x}！",
 "You evade {x}!": "你躲开了{x}！",
 "You evade the {x}!": "你躲开了{x}！",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
