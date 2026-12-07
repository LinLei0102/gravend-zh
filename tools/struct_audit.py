# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
qcount = lambda s: s.count('"') // 2
qn_cjk = lambda s: s.count("“")
sent = lambda s: len(re.findall(r"[.!?]+", s))
flags = {"quote": [], "term": [], "sent": []}
for k, v in d.items():
    if not isinstance(v, str):
        continue
    kq, vq = qcount(k), qn_cjk(v)
    if kq >= 2 and vq and abs(kq - vq) >= 1:
        flags["quote"].append((k, v, kq, vq))
    ks = sent(k); vs = len(re.findall(r"[。！？]", v))
    if ks >= 3 and vs and abs(ks - vs) >= 2:
        flags["sent"].append((k, v, ks, vs))
    kt = k.strip()[-1:]
    vt = v.strip()[-1:]
    if kt in ".!?" and vt in "。！？":
        if (kt == "?") != (vt == "？"):
            flags["term"].append((k, v, kt, vt))
for name, arr in flags.items():
    print(name.upper(), len(arr))
for k, v, a, b in flags["quote"][:10]:
    print("  Q", a, "vs", b, "|", repr(k)[:44], "=>", repr(v)[:34])
for k, v, a, b in flags["term"][:10]:
    print("  T", a, "vs", b, "|", repr(k)[:44], "=>", repr(v)[:34])
