import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k in list(d.keys()):
    if k.startswith("You can feel it now") or k.startswith("The air tightens"):
        print("KEY", repr(k)[:220])
        print("VAL", repr(d[k])[:220])
