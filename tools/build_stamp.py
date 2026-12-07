# -*- coding: utf-8 -*-
import io, os, time, hashlib, glob, re
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
stamp = time.strftime("%m%d-%H%M%S")
src = io.open(os.path.join(BASE, "tools/dom_patch_template.js"), encoding="utf-8").read()
out = src.replace("__BUILD__", "2026-dict-" + stamp)
p = os.path.join(DIST, "assets", "zh-dialogue-patch.js")
io.open(p, "w", encoding="utf-8", newline="").write(out)
data = open(p, "rb").read()
name = "zh-dialogue-patch.%s.js" % stamp
open(os.path.join(DIST, "assets", name), "wb").write(data)
idx = os.path.join(DIST, "index.html")
s = io.open(idx, encoding="utf-8").read()
s = re.sub(r"assets/zh-dialogue-patch(?:\.[0-9A-Za-z\-]+)?\.js(\?v=\d+)?", "assets/%s?v=%d" % (name, int(time.time())), s)
io.open(idx, "w", encoding="utf-8").write(s)
for f in glob.glob(os.path.join(DIST, "assets", "zh-dialogue-patch.*.js")):
    if not f.endswith(name):
        try: os.remove(f)
        except OSError: pass
print("BUILD", stamp, "SIZE", len(data))
