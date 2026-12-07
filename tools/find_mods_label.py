import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for kw in ["赋予", "属性: ", "Splinter Defense"]:
    ms = list(re.finditer(re.escape(kw), s))
    print("###", kw, len(ms))
    for m in ms[:4]:
        print("   ", s[max(0,m.start()-220):m.start()+160].replace(chr(10)," | ")[:380])
