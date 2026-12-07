import re
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
for kw in ["fungalHearts.yml", "qGolem", "$A=", "AE="]:
    ms = list(re.finditer(re.escape(kw), src))
    print("###", kw, len(ms))
    for m in ms[:3]:
        print("   ", src[max(0,m.start()-180):m.start()+180].replace(chr(10), " | "))
