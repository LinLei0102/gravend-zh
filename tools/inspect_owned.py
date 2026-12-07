import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "Owned" in k or "Owned" in str(v):
        if "{" in k or "{" in str(v): print(repr(k), "->", repr(v))
