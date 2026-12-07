import os
p = r"D:/自制产物/Gravend 汉化/dist/index.html"
s = open(p, encoding="utf-8").read()
tag = '<script src="/assets/zh-settings-lang.js"></script>'
if "zh-settings-lang" not in s:
    s = s.replace("</body>", "  " + tag + chr(10) + "  </body>")
    open(p, "w", encoding="utf-8", newline="").write(s)
print("OK", "zh-settings-lang.js" in open(p, encoding="utf-8").read())
