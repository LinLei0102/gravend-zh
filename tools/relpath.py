# -*- coding: utf-8 -*-
import io, os, glob
BASE = r"D:/自制产物/Gravend 汉化"
DOCS = os.path.join(BASE, "docs")
BT = chr(96)
files = glob.glob(os.path.join(DOCS, "assets", "*.js")) + glob.glob(os.path.join(DOCS, "assets", "*.css"))
changed = 0
for p in files:
    s = io.open(p, encoding="utf-8", errors="replace").read()
    o = s
    s = s.replace('"/assets/', '"assets/')
    s = s.replace("'/assets/", "'assets/")
    s = s.replace(BT + "/assets/", BT + "assets/")
    s = s.replace("(/assets/", "assets/")
    if s != o:
        io.open(p, "w", encoding="utf-8", newline="").write(s)
        changed += 1
print("REWRITTEN_FILES", changed)
idx = os.path.join(DOCS, "index.html")
h = io.open(idx, encoding="utf-8").read()
h = h.replace('"/pwa-192.png"', '"pwa-192.png"')
io.open(idx, "w", encoding="utf-8", newline="").write(h)
print("ABS_LEFT", io.open(os.path.join(DOCS, "assets", "index-dyHaWIeK.js"), encoding="utf-8", errors="replace").read().count('"/assets/'))
