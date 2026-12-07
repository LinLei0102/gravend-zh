import os, yaml, json, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"extracted/data/dialogue/npcs/destroyingAngel.yml")
d = yaml.safe_load(open(p, encoding="utf-8"))
v = d["entries"][5]["text"]
print("REPR", repr(v))
dd = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k in dd:
    if k.startswith("The Destroying Angel studies"):
        print("DICT_KEY", repr(k), "->", repr(dd[k][:40]))
print("EXACT_IN", v.strip() in dd)
