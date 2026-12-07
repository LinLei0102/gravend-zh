import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "{n} STEP REMAINING": "剩余 {n} 步",
 "{n} STEPS REMAINING": "剩余 {n} 步",
 "{n} step remaining": "剩余 {n} 步",
 "{n} steps remaining": "剩余 {n} 步",
 "STEP REMAINING": "剩余步数",
 "STEPS REMAINING": "剩余步数",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
