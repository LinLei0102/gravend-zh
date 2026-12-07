import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
zh = "排名 = 已购买 → 计划。价格 = 升到下一级的花费；降低排名时则全额退还。降低排名按原价退还威望，不收手续费。"
for k in [
 "Rank = purchased → planned. Price = the next rank cost, or a full refund when decreasing ranks. Rank decreases refund Prestige at full price; no refund fee.",
 "Rank = purchased → planned. Price = the next rank cost, or a full refund when decreasing ranks. Rank decreases refund Prestige at full price, no refund fee.",
]:
    d[k] = zh
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
