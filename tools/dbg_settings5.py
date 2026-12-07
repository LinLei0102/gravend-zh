import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pats = [r'\["label","description","keywords"\]', r'"keywords"', r'Set\(\["label"']
for p in pats:
    ms = list(re.finditer(p, s))
    print("###", p, len(ms))
    for m in ms[:3]:
        print("   ", s[max(0,m.start()-260):m.start()+260].replace(chr(10)," | ")[:520])
