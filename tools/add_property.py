import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "PROPERTY {n}/{m}": "房产 {n}/{m}",
 "PROPERTY": "房产", "Property": "房产", "property": "房产",
 "Properties": "房产",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
