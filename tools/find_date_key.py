import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
dt = "12/6/2026, 1:30:41 AM"
for k, v in d.items():
    if k and k in dt: print("KEY", repr(k), "->", repr(v))
print("---")
for k, v in d.items():
    if "分钟" in str(v): print("VAL", repr(k), "->", repr(v)[:50])
