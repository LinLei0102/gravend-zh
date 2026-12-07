import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["The Scarecrow"] = "稻草人"
d["对话: The Scarecrow"] = "对话：稻草人"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("OK", len(d))
