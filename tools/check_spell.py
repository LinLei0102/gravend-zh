import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    if "可用的法术" in str(v) or "Current:" in k or v == "当前：":
        print(repr(k)[:70], "->", repr(v)[:60])
print("--- 涌动")
for k, v in d.items():
    if "涌动" in str(v) or "Surge" in k:
        print(repr(k)[:60], "->", repr(v)[:50])
