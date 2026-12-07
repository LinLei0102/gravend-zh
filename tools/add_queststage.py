import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "You have cleansed the corruption from {x}.": "你已净化{x}的腐化。",
 "You have cleansed the corruption from {x}": "你已净化{x}的腐化",
 "Confront the {x} in {y}": "在{y}直面{x}",
 "Confront the {x} in {y}.": "在{y}直面{x}。",
 "Drive back the corruption in {x}": "击退{x}的腐化",
 "Drive back the corruption in {x}.": "击退{x}的腐化。",
 "A terrible presence remains.": "仍有可怕的存在残留。",
 "Face it.": "去面对它。",
 "A terrible presence remains. Face it.": "仍有可怕的存在残留。去面对它。",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
