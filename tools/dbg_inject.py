import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
i = s.find("locales/zh-Hans/uiText/settings.yml")
print("IDX", i)
if i > 0:
    print("BEFORE", s[max(0,i-320):i+40].replace(chr(10)," | "))
    j = s.rfind("Object.assign({", 0, i)
    print("MAP_HEAD", s[j:j+200].replace(chr(10)," "))
    print("DIST_FROM_MAP", i-j)
