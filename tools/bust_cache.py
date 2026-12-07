import re, os, time
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "dist/index.html")
s = open(p, encoding="utf-8").read()
v = str(int(time.time()))
s = re.sub(r'/assets/(zh-[a-z-]+[.]js)(\?v=\d+)?', lambda m: "/assets/" + m.group(1) + "?v=" + v, s)
open(p, "w", encoding="utf-8", newline="").write(s)
print(re.findall(r"/assets/zh-[a-z-]+[.]js\?v=\d+", s))