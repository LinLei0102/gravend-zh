import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Altar"] = "祭坛"
d["Altar is complete here."] = "此处的祭坛已完成。"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
ks = list(d.keys())
for i in range(1650, 1658):
    print(i, repr(ks[i])[:70])
    print("   =>", repr(str(d[ks[i]])[:60]))
print("FIXED")
