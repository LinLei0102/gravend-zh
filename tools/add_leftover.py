import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d['The Destroying Angel studies you for a long moment.' + chr(10) + chr(10) + '"You came back."'] = '毁灭天使久久地打量着你。' + chr(10) + chr(10) + '“你回来了。”'
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
