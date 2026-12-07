import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pats = [r'Current:${', r',Current:', r'}, Current', r'Spells available']
for p in pats:
    ms = list(re.finditer(p, s))
    print("###", p, len(ms))
    for m in ms[:3]:
        print("   ", s[max(0,m.start()-180):m.start()+180].replace(chr(10)," | ")[:360])
