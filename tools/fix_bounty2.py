# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
PLACES = {"DMV": "车管所", "Museum": "博物馆", "Dead Station": "死寂车站"}
BOUNTY = re.compile(r"^Bounty: (.+) \((\d+)\)$")
n = 0
for k in list(d.keys()):
    m = BOUNTY.match(k)
    if not m:
        continue
    place, num = m.group(1), m.group(2)
    if place in PLACES:
        d[k] = "悬赏：%s（%s）" % (PLACES[place], num); n += 1
print("FIXED_MORE", n)
for k in list(d.keys()):
    if k.startswith("Five clears") or k.startswith("Ten clears") or k.startswith("Twenty") or k.startswith("Thirty"):
        print(repr(k)[:70], "=>", repr(str(d[k])[:44]))
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
