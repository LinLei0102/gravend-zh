# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Apply changes": "应用变更",
 "Allow Flesh Merchant Golems to spend gold to buy Blank Golems": "允许血肉商人魔像花费金币购买空白魔像",
 "Adjust ranks freely. Lowering a rank refunds its full price; changes apply together.": "可自由调整排名。降低排名会全额退还其价格；所有变更一并生效。",
 "Rank = purchased → planned. Price = the next rank cost, or a full refund when decreasing ranks. Rank decreases refund Prestige at full price, no refund fee.": "排名 = 已购买 → 计划。价格 = 升到下一级的花费；降低排名时则全额退还。降低排名按原价退还威望，不收手续费。",
 "Net:": "净计：",
 "Net": "净计",
 "After:": "变更后：",
 "Max {n} PP": "最大 {n} PP",
 "Convert XP": "转换经验",
 "Recall": "回溯",
 "Recall ×{n}": "回溯 ×{n}",
 "Adjust ranks freely.": "可自由调整排名。",
})
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("OK", len(d))
