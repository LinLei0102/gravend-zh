import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
ms = list(re.finditer(r"settings[.]yml", s))
print("HITS", len(ms))
for m in ms:
    print("---", s[max(0,m.start()-300):m.start()+120].replace(chr(10)," | ")[:420])
