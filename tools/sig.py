BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for pos in (5334993, 5338728):
    start = s.rfind("function ", 0, pos)
    print("SIG@", pos, "=>", s[start:start+240].replace(chr(10), " "))
    print()
