# -*- coding: utf-8 -*-
import json, io
d = json.load(io.open(r"D:/自制产物/Gravend 汉化/data/dom_dict2.json", encoding="utf-8"))
for probe in ["swallowed almost whole", "scored with deliberate ritual marks", "glassy arcade", "slick corridor disappears"]:
    hit = [k for k in d if probe in k]
    print(probe, "->", len(hit), (d[hit[0]][:36] if hit else ""))
print("KEYS_WITH_passage", sum(1 for k in d if "passage" in k.lower()))
