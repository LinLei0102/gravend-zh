import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
k = "The gate is locked. A skilled locksmith could pick this."
print("BEFORE:", d.get(k))
d[k] = "大门锁着。有经验的锁匠能撬开。"
d["The gate is locked."] = "大门锁着。"
d["A skilled locksmith could pick this."] = "有经验的锁匠能撬开。"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
