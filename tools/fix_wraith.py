import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Wraith Ward"] = "幽魂护符"
d["Wraith"] = "幽魂"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("Wraith Ward ->", d["Wraith Ward"])
