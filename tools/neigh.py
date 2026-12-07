import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
i = ks.index("Chef")
for j in range(max(0,i-10), min(len(ks), i+14)):
    print(j, repr(ks[j])[:52], "->", repr(str(d[ks[j]])[:36]))
