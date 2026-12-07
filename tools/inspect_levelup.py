import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
ks = [k for k in d if k.startswith("When you level up")]
print("DICT_KEYS", len(ks))
for k in ks: print("  ", k[:80], "->", d[k][:40])
src = open(os.path.join(BASE,"dist/assets/zh-dialogue-patch.js"), encoding="utf-8").read()
print("IN_PATCH", src.count("When you level up"))
i = src.find("When you level up")
print("CTX", src[max(0,i-80):i+40].replace(chr(10)," "))
