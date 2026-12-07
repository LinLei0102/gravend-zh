import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
print("HAS:", d.get("I'll speak to it."))
ks = [k for k in d if k.lower().startswith("i'll ")]
print("COUNT I'll", len(ks))
miss = [k for k in ks if not d[k]]
print("EMPTY", miss[:5])
