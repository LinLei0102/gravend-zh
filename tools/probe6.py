import re
BASE = r"D:/自制品"
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
for kw in ["combatLog", "u3e=", "stats.yml"]:
    ms = list(re.finditer(re.escape(kw), s))
    print("###", kw, len(ms))
    for m in ms[:4]:
        print("  ", s[max(0,m.start()-260):m.start()+260].replace(chr(10)," | ")[:520])
