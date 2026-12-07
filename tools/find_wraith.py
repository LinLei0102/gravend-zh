import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "Wraith" in k and ("护符" in str(v) or "Ward" in k):
        print(repr(k)[:60], "=>", repr(v)[:40])
