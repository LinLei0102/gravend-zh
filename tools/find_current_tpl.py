import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for m in re.finditer(r"Current:", s):
    seg = s[max(0,m.start()-120):m.start()+160]
    if "$" in seg or "children:[" in seg:
        print("---", seg.replace(chr(10)," | ")[:300])
