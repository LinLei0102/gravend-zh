# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
sus = []
for k, v in d.items():
    if not isinstance(v, str): continue
    s = v.strip()
    # 短标签却翻了整句
    if len(k) <= 14 and s.endswith("。") and len(s) > 10 and not k.rstrip().endswith("."):
        sus.append(("短键长句", k, s))
    # 键含 Recipe/Chef/Job 但译文风马牛
    if "Recipe" in k and "配方" not in s:
        sus.append(("Recipe", k, s))
    if k.endswith("Job") and "职业" not in s and "转职" not in s:
        sus.append(("Job", k, s))
print("SUSPICIOUS", len(sus))
for t, k, s in sus[:40]:
    print(t, "|", repr(k)[:48], "->", repr(s)[:40])
