import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k in ["Iron Stance","Concoction Smash","Judgment Blow","Poison Glove","Show only equipable","Hide owned","Need —","Need: {n}","Reduced by enemy DEF.","Guaranteed hits: {n}."]:
    print(repr(k), "->", repr(d.get(k)))
