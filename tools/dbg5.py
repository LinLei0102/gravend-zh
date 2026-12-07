import re
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
for var in ["Ywa","Uwa"]:
    ms = list(re.finditer(r"[^A-Za-z0-9_$]" + var + r"[^A-Za-z0-9_$]", src))
    print("###", var, len(ms))
    for m in ms[:6]:
        print("   ", src[max(0,m.start()-150):m.start()+150].replace(chr(10)," | "))
