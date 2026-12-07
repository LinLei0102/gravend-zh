# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
 "I'll speak to it.": "我去跟它说。",
 "I'll speak to it": "我去跟它说",
 "I'll speak to them.": "我去跟他们说。",
 "I'll speak to him.": "我去跟他说。",
 "I'll speak to her.": "我去跟她说。",
 "I'll talk to it.": "我去和它谈谈。",
}
d.update(add)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
# 扫描：所有 I'll / I will 开头但词表缺失的变体
print("ADDED", len(add), "TOTAL", len(d))
