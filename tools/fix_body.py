import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
print("OLD Body:", d.get("Body"), "| Body.:", d.get("Body."))
d["Body"] = "躯干"
d["Body."] = "躯干"
d["No matching gear."] = "没有匹配的装备。"
d["No matching gear"] = "没有匹配的装备"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("NEW Body:", d["Body"])
