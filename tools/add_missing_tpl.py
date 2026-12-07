import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Missing {item}: needs {n}, you have {m}.": "缺少{item}：需要 {n}，你有 {m}。",
 "Missing {item}: needs {n}, you have {m}": "缺少{item}：需要 {n}，你有 {m}",
 "needs {n}, you have {m}.": "需要 {n}，你有 {m}。",
 "Missing": "缺少",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
