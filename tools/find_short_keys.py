import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
sus = [(k, v) for k, v in d.items() if len(k) <= 3]
print("SHORT_KEYS", len(sus))
for k, v in sus[:40]: print(repr(k), "->", repr(v))
print("--- keys containing 分钟")
for k, v in d.items():
    if "分钟" in v and len(k) <= 6: print(repr(k), "->", repr(v))
