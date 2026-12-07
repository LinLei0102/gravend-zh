import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if k in ("Chemist","Chemist Golem","Chemist's Kitchen","Choose a Job","Choose a Recipe") or ("化学家魔像" in str(v)):
        print(repr(k)[:40], "->", repr(v)[:40])
print("---")
for k in ["Chef","Chef Recipes","Chefs","Chef’s Kitchen","Chemist","Chemist’s Kitchen","Chemist Golem"]:
    print(repr(k), "->", repr(d.get(k)))
