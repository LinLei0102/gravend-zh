import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "重校准" in str(v) or "Recalibrat" in k or "Respec" in k or "Realign" in k:
        print(repr(k)[:70], "->", repr(v)[:40])
