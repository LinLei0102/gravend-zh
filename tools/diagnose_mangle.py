import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
print("SINGLE_CHAR_KEYS", [(k, v) for k, v in d.items() if len(k) <= 2])
print("--- keys containing 'm' as token")
for k, v in d.items():
    if k in ("m", "M", "s", "S", "{n}m"): print("HIT", repr(k), repr(v))
print("--- keys starting with From")
for k, v in list(d.items()):
    if k.startswith("From") and len(k) < 30: print(repr(k), "->", repr(v))
print("--- Owned keys")
for k, v in list(d.items()):
    if "Owned" in k: print(repr(k), "->", repr(v))
