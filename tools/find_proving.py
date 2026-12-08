# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
idxs = [m.start() for m in re.finditer("proving your", s)]
print("COUNT", len(idxs))
for i in idxs[:3]:
    print("----")
    print(s[max(0,i-260):i+320].replace(chr(10), " "))
