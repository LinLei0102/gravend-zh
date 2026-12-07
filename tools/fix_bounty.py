# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
BOUNTY = re.compile(r"^Bounty: (.+) \((\d+)\)$")
fixed, need = 0, []
for k in list(d.keys()):
    m = BOUNTY.match(k)
    if not m:
        continue
    place, n = m.group(1), m.group(2)
    zhp = d.get(place)
    if isinstance(zhp, str) and zhp and not re.search(r"[A-Za-z]", zhp):
        d[k] = "悬赏：%s（%s）" % (zhp, n)
        fixed += 1
    else:
        need.append(place)
print("BOUNTY_FIXED", fixed, "PLACES_MISSING", sorted(set(need))[:20])
num = re.compile(r"\d[\d,\.]*")
rest = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kn = set(n.replace(",", "") for n in num.findall(k))
    vn = set(n.replace(",", "") for n in num.findall(v))
    if kn and vn and not (kn & vn):
        rest.append((k, v))
print("REMAIN", len(rest))
for k, v in rest[:20]:
    print("  ", repr(k)[:60], "=>", repr(v)[:40])
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
