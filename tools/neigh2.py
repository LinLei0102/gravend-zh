import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
for j in range(5470, 5540):
    print(j, repr(ks[j])[:50], "->", repr(str(d[ks[j]])[:34]))
