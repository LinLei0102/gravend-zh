import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k in ["The Scarecrow","Scarecrow","对话: The Scarecrow","对话: The Scarecrow."]:
    print(repr(k), "->", repr(d.get(k)))
print("COUNT with Scarecrow:", sum(1 for k in d if "Scarecrow" in k))
