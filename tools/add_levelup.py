import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
k2 = "When you level up, you gain {a} based on your current {b}. By donating all your {d}, you can level up again as a different {b}, potentially with better {a} growth. Your {c} stays the same."
d[k2] = "升级时，你会根据当前{b}获得{a}。捐出全部的{d}后，你可以作为另一个{b}再次升级，可能获得更好的{a}成长。你的{c}保持不变。"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
