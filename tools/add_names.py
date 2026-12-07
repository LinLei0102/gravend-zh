import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
for k, v in {"Elder":"长老","Professor":"教授","Stranger":"陌生人","Prophet":"先知","Hunter":"猎人","Witch":"女巫","Kraken":"海妖","Mason":"石匠","Carpenter":"木匠","Gina":"吉娜","Joel":"乔尔","Tommy":"汤米","Monica":"莫妮卡","Vell":"维尔","Maeve":"梅芙","Amie":"艾米","Arnie":"阿尼","Amber":"琥珀","Hollow":"霍洛","Rynn":"琳恩"}.items():
    d.setdefault(k, v)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(d))
