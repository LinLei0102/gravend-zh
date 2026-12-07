# -*- coding: utf-8 -*-
import io, re
BASE = r"D:/自制产物/Gravend 汉化"
idx = BASE + "/dist/index.html"
h = io.open(idx, encoding="utf-8").read()
# 取出 head 里的两个非主补丁脚本
keep = []
for name in ["zh-dom-patch", "zh-settings-lang"]:
    m = re.search(r'<script src="/assets/%s\.js\?v=\d+"></script>' % name, h)
    if m:
        keep.append(m.group(0))
        h = h.replace(m.group(0), "")
block = "".join(keep)
if "</body>" in h:
    h = h.replace("</body>", "    " + block + "\n  </body>", 1)
else:
    h = h + block
io.open(idx, "w", encoding="utf-8").write(h)
print("HEAD_KEEPS_DIALOGUE", "zh-dialogue-patch" in h.split("</head>")[0])
print("BODY_HAS_OTHERS", block[:80])
