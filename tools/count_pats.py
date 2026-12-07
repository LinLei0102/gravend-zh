import os, re
BASE = r"D:/自制产物/Gravend 汉化"
src = open(os.path.join(BASE,"dist/assets/zh-dialogue-patch.js"), encoding="utf-8").read()
pats = re.findall(r'"\^When[^"]{0,500}"', src)
print("COUNT", len(pats))
for p in pats:
    print("---")
    print(p[:400])
