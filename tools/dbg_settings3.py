import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for m in list(re.finditer(r'"[^"]*settings[.]yml"', s))[:12]:
    print("HIT", s[max(0,m.start()-160):m.start()+120].replace(chr(10)," | ")[:280])
    print()
