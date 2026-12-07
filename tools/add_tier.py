import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Progress:": "进度：", "Progress: {n} / {m}": "进度：{n} / {m}",
 "Tier {n}": "层级 {n}", "Tier": "层级",
 "Curio & Supply": "珍奇与补给",
 "Threshold Armory": "门槛军械库",
 "Scavenged Goods": "拾荒货品",
 "Hunter\u2019s Feed": "猎人的饲料",
 "Hunter's Feed": "猎人的饲料",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
