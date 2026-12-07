import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
k = "You would move even faster if you built roads here with a Construction job."
print("BEFORE:", d.get(k))
d[k] = "若能用「建筑」职业在此处修路，移动还会更快。"
d["You would move even faster if you built roads here with a Construction job"] = "若能用「建筑」职业在此处修路，移动还会更快"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
