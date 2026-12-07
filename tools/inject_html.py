import os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "dist/index.html")
s = open(p, encoding="utf-8").read()
tag = '<script src="/assets/zh-dom-patch.js"></script>'
if "zh-dom-patch" not in s:
    s = s.replace("</body>", "  " + tag + chr(10) + "  </body>")
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("INJECTED")
else:
    print("ALREADY")
print(s[-400:])
