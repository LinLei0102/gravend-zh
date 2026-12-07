import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
idx = [i for i, k in enumerate(ks) if "Altar" in k]
print("COUNT", len(idx))
for i in idx:
    k = repr(ks[i])[:60]
    v = repr(str(d[ks[i]]))[:44]
    print(i, k, "=>", v)
