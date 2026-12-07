import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
before = {k: d.get(k) for k in ("Acc.", "Acc", "Head.", "Body.", "Leg.")}
d.update({
 "Acc.": "饰品", "Acc": "饰品",
 "Head.": "头部", "Body.": "腹部", "Leg.": "腿部",
 "Accessory": "饰品", "Accessories": "饰品",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("BEFORE", before)
print("TOTAL", len(d))
