import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for m in re.finditer(r'"(Each [^"]{0,90})"', s):
    print("EACH:", m.group(1))
for m in re.finditer(r'"([A-Za-z ,.=%×+\-]{10,80}\b[0-9]+\b[A-Za-z ,.=%×+\-]{0,40})"', s):
    t = m.group(1)
    if "Max" in t or "reduces" in t or "increases" in t:
        print("NUM :", t)
