# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
outdir = os.path.join(BASE, "data/audit")
os.makedirs(outdir, exist_ok=True)
regions = {"dlg": list(range(1780, 1895)), "ui": list(range(5405, 5470))}
for name, idx in regions.items():
    rows = [{"i": i, "en": ks[i]} for i in idx]
    json.dump(rows, open(os.path.join(outdir, "src_" + name + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    # 拆两片
    half = (len(rows) + 1) // 2
    for k in range(2):
        part = rows[k*half:(k+1)*half]
        if part:
            json.dump(part, open(os.path.join(outdir, "in_" + name + str(k) + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            print(name, k, len(part), part[0]["i"], part[-1]["i"])
