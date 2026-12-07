# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
fix = {
 "Try again": "请重试。",
 "3 Challenges": "3 项挑战",
 "4 Challenges": "4 项挑战",
 "5 paylines": "5 条支付线",
 "500 Masons": "500 名石匠",
 "Activity:": "活动：",
 "After changes": "变更后",
 "Base": "基础",
 "Burning Trap": "燃烧陷阱",
 "Buyable": "可购买",
 "Combat Scrolls": "战斗卷轴",
 "Combat timing:": "战斗计时：",
 "Complete: Choose a Job": "完成：选择职业",
 "Compress Trout": "压缩鳟鱼",
}
n = 0
for k, v in fix.items():
    if k in d:
        d[k] = v; n += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("FIXED", n, "TOTAL", len(d))
