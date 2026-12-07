import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for pat in [r'Current: "', r'", Current', r'Current:', r'availableLabel']:
    ms = list(re.finditer(pat, s))
    print("###", pat, len(ms))
    for m in ms[:3]:
        print("   ", s[max(0,m.start()-200):m.start()+200].replace(chr(10)," | ")[:400])
