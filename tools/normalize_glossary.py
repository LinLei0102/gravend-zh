# -*- coding: utf-8 -*-
import json, io
p = r"D:/自制产物/Gravend 汉化/data/dom_dict2.json"
d = json.load(io.open(p, encoding="utf-8"))
MAP = {"界槛": "门槛", "界门": "门槛", "海市蜃楼": "蜃景", "潜伏者": "潜行者", "银之城": "白银城", "暗夜猫头鹰": "夜鸮"}
n = 0
for k, v in list(d.items()):
    if not isinstance(v, str): continue
    nv = v
    for a, b in MAP.items():
        if a in nv: nv = nv.replace(a, b)
    if nv != v:
        d[k] = nv
        n += 1
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("NORMALIZED_VALUES", n)
