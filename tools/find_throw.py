import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "投掷加成" in str(v) or "Throw" in k and "hit" in k.lower():
        print(repr(k)[:80], "->", repr(v)[:50])
print("--- no matching")
for k, v in d.items():
    if "matching" in k.lower():
        print(repr(k), "->", repr(v))
