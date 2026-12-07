# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
rows = [{"i": i, "en": k} for i, k in enumerate(d.keys()) if re.search(r"\bclears\b", k, re.I)]
out = os.path.join(BASE, "data/audit")
json.dump(rows, open(os.path.join(out, "in_clear0.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ROWS", len(rows))
