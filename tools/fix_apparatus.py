import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d["Confirm Job"] = "确认职业"
d["Apparatus"] = "装置"
d["Apparatus Recalibration"] = "装置重校准"
d["Confirm Recalibration"] = "确认重校准"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("Confirm Job ->", d["Confirm Job"], "| Apparatus ->", d["Apparatus"])
