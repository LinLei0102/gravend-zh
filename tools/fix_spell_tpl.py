import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Spells available for {job}"] = "法术可用职业：{job}"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ok")
