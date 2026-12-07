import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Buy Remaining (": "购买剩余（", "Buy Remaining": "购买剩余", "Buy Remaining (10)": "购买剩余（10）",
 "Buy Remaining (": "购买剩余（",
 "^": 0,
})
d.pop("^", None)
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
