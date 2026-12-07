import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
print("BEFORE:", d.get("Cleansing progress:"))
miss = [k for k in ["Cleansing progress:", "Cleansing", "Progress:", "progress:"] if k not in d]
print("MISSING:", miss)
d.update({
 "Cleansing progress:": "净化进度：", "Cleansing progress": "净化进度", "Cleansing": "净化",
 "Progress:": "进度：", "progress:": "进度：",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
