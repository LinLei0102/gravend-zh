# -*- coding: utf-8 -*-
import json, io, re
p = r"D:/自制产物/Gravend 汉化/data/dom_dict2.json"
d = json.load(io.open(p, encoding="utf-8"))
n_short = n_prefix = 0
for k, v in list(d.items()):
    if not isinstance(v, str) or not v: continue
    nv = v
    if re.search(r"[\u4e00-\u9fff]", nv):
        if re.search(r":[a-z0-9_]{2,}:", nv):
            nv = re.sub(r"[ \t]*:[a-z0-9_]{2,}:[ \t]*", " ", nv)
            n_short += 1
        if re.match(r"^(?:[a-z0-9]+_){1,4}(?=[\u4e00-\u9fff])", nv):
            nv = re.sub(r"^(?:[a-z0-9]+_){1,4}(?=[\u4e00-\u9fff])", "", nv)
            n_prefix += 1
        nv = re.sub(r"[ \t]{2,}", " ", nv).strip()
    if nv != v:
        d[k] = nv
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("SHORTCODE_CLEANED", n_short, "PREFIX_CLEANED", n_prefix, "TOTAL", len(d))
