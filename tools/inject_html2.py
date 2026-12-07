import os
p = r"D:/自制产物/Gravend 汉化/dist/index.html"
s = open(p, encoding="utf-8").read()
tag = '<script src="/assets/zh-dialogue-patch.js"></script>'
if "zh-dialogue-patch" not in s:
    s = s.replace("</body>", "  " + tag + chr(10) + "  </body>")
    open(p, "w", encoding="utf-8", newline="").write(s)
print(s[-320:])
