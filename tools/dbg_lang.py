import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
i = s.find("language.zhHans")
print("COUNT", s.count("language.zhHans"))
for m in list(re.finditer(r"language[.]zhHans", s))[:3]:
    print("---", s[max(0,m.start()-900):m.start()+200].replace(chr(10)," | ")[:1200])
