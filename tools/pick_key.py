import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
k = [x for x in d if x.startswith("Gain +10 Stamina")][0]
json.dump({"key": k, "val": d[k]}, open(os.path.join(BASE,"data/_t.json"),"w",encoding="utf-8"), ensure_ascii=False)
print(len(k), repr(k[:60]))
