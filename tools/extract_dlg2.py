import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
rows = [{"i": i, "en": ks[i]} for i in range(1640, 1706)]
out = os.path.join(BASE, "data/audit")
json.dump(rows, open(os.path.join(out, "in_dlg2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ROWS", len(rows))
