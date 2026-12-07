# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:/自制产物/Gravend 汉化"
idx = os.path.join(BASE, "dist/index.html")
h = io.open(idx, encoding="utf-8").read()
m = re.search(r"\s*<script src=\"/assets/zh-dialogue-patch[^\"]*\"></script>", h)
tag = m.group(0).strip() if m else ""
if tag:
    h = h.replace(m.group(0), "", 1)
    h = h.replace("</body>", "  " + tag + "\n  </body>", 1)
    io.open(idx, "w", encoding="utf-8", newline="").write(h)
print("MOVED", bool(tag))
print("HEAD_HAS_PATCH", "zh-dialogue-patch" in h.split("</head>")[0])
