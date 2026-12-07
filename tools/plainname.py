# -*- coding: utf-8 -*-
import io, os, glob, shutil
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
# 1) index.html 从原站复制，只在 body 末尾加补丁标签
h = io.open(os.path.join(BASE, "site-original/index.html"), encoding="utf-8").read()
tag = '<script src="/assets/zh-dialogue-patch.1207-065036.js"></script>'
h = h.replace("</body>", "  " + tag + "\n  </body>", 1)
io.open(os.path.join(DIST, "index.html"), "w", encoding="utf-8", newline="").write(h)
# 2) 把本地化主包放到原始文件名上
src = os.path.join(DIST, "assets", "index-dyHaWIeK.1207-064646.js")
dst = os.path.join(DIST, "assets", "index-dyHaWIeK.js")
if os.path.exists(src):
    shutil.copyfile(src, dst)
print("INDEX_REF", "index-dyHaWIeK.js" in h, "TAG", "zh-dialogue-patch" in h)
print("BUNDLE_SIZE", os.path.getsize(dst))
