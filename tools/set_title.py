# -*- coding: utf-8 -*-
import json, io, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(io.open(p, encoding="utf-8"))
d.update(json.load(io.open(os.path.join(BASE, "data/audit/fix46.json"), encoding="utf-8")))
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
# 首页 <title>
idx = os.path.join(BASE, "dist/index.html")
h = io.open(idx, encoding="utf-8").read()
m = re.search(r"<title>(.*?)</title>", h, re.S)
print("TITLE_BEFORE", m.group(1).strip() if m else None)
if m:
    old = m.group(1)
    if "墓终" not in old:
        new = old.replace("Gravend", "墓终")
        h = h.replace("<title>" + old + "</title>", "<title>" + new + "</title>", 1)
        io.open(idx, "w", encoding="utf-8", newline="").write(h)
        print("TITLE_AFTER", new.strip())
