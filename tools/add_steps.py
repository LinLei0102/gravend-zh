import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
steps = {
 "stations": "驿站", "farming": "耕作", "scribing": "抄写", "golemWorkshop": "魔像工坊",
 "tileLegitimacy": "地块合法性", "viableLandSilver": "可售土地银币", "fishing": "钓鱼",
 "mining": "采矿", "mirageGold": "蜃景金币", "properties": "地产",
 "deathCheck": "死亡检查", "scrounging": "拾荒", "silverMarketAuto": "白银市场结算",
 "golemPlancks": "魔像普朗克",
}
for k, v in steps.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
