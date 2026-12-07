import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
for k, v in d.items():
    s = str(v)
    if "此处的祭坛" in s or ("altar" in k.lower() and "complete" in k.lower()):
        print(repr(k)[:80], "=>", repr(s)[:50])
