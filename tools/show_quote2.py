# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
anchors = ["汤米眯眼看着你", "他的影子点了点头", "琳恩伸手去取你的", "琳恩的手指悬在", "他打开外套", "琳恩默默地读着阿尼"]
for k, v in d.items():
    if not isinstance(v, str): continue
    if any(a in v for a in anchors):
        print("EN:", k.replace("\n", " | ")[:300])
        print("ZH:", v.replace("\n", " | ")[:100])
        print()
