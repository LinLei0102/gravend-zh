# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
SEP = re.compile(r"\\+n")
added = 0
for k, v in list(d.items()):
    if not SEP.search(k): continue
    ens = [x.strip(" \\") for x in SEP.split(k)]
    zhs = [x.strip(" \\") for x in SEP.split(str(v))]
    if len(ens) != len(zhs):
        continue
    for en, zh in zip(ens, zhs):
        if len(en) > 3 and zh and en not in d:
            d[en] = zh; added += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "TOTAL", len(d))
