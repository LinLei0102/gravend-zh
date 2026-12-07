# -*- coding: utf-8 -*-
import io, os, time, re, glob
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
stamp = time.strftime("%m%d-%H%M%S")
p = os.path.join(DIST, "assets", "zh-dialogue-patch.js")
s = io.open(p, encoding="utf-8").read()
s = s.replace("__BUILD__", "2026-dict-" + stamp)
io.open(p, "w", encoding="utf-8", newline="").write(s)
name = "zh-dialogue-patch.%s.js" % stamp
open(os.path.join(DIST, "assets", name), "w", encoding="utf-8", newline="").write(s)
idx = os.path.join(DIST, "index.html")
h = io.open(idx, encoding="utf-8").read()
h = re.sub(r"assets/zh-dialogue-patch(?:\.[0-9A-Za-z\-]+)?\.js(\?v=\d+)?", "assets/%s?v=%d" % (name, int(time.time())), h)
io.open(idx, "w", encoding="utf-8").write(h)
for f in glob.glob(os.path.join(DIST, "assets", "zh-dialogue-patch.*.js")):
    if not f.endswith(name):
        try: os.remove(f)
        except OSError: pass
print("STAMPED", name, "SIZE", len(s), "VER_OK", ("2026-dict-" + stamp) in s)
