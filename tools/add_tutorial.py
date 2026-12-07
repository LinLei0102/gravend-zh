import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "TUTORIAL NOTE": "教程提示", "Tutorial Note": "教程提示", "Tutorial note": "教程提示",
 "Tutorial": "教程", "TUTORIAL": "教程",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
