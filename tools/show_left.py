import json, os
BASE = r"D:/自制产物/Gravend 汉化"
left = json.load(open(os.path.join(BASE,"data/left.json"), encoding="utf-8"))
for l in left: print(l[0], "|", l[1], "|", repr(l[2])[:70])
