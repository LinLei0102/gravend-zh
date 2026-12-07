# -*- coding: utf-8 -*-
"""构建收尾：主包固定用原始文件名，index.html = 原站文件 + 一行补丁标签。
"""
import io, os, glob, re, time
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
ASSETS = os.path.join(DIST, "assets")

# 1) 找到最新补丁文件
patches = sorted(glob.glob(os.path.join(ASSETS, "zh-dialogue-patch.*.js")),
                 key=os.path.getmtime, reverse=True)
name = os.path.basename(patches[0]) if patches else "zh-dialogue-patch.js"
# 2) 保证基础补丁文件存在（index.html 只引用带 stamp 的那个）
# 3) index.html = 原站 + 标签
h = io.open(os.path.join(BASE, "site-original/index.html"), encoding="utf-8").read()
tag = '<script src="/assets/%s?v=%d"></script>' % (name, int(time.time()))
h = h.replace("</body>", "  " + tag + "\n  </body>", 1)
# 中文标题（原站是 <title>Gravend</title>）
import re as _re
h = _re.sub(r"<title>[^<]*</title>", "<title>墓终</title>", h, count=1)
io.open(os.path.join(DIST, "index.html"), "w", encoding="utf-8", newline="").write(h)

# 4) 主包固定名（不要 hash，游戏会校验自身资源名，改名会触发重载）
plain = os.path.join(ASSETS, "index-dyHaWIeK.js")
hashed = sorted(glob.glob(os.path.join(ASSETS, "index-dyHaWIeK.*.js")), key=os.path.getmtime, reverse=True)
if hashed:
    data = io.open(hashed[0], encoding="utf-8").read()
    io.open(plain, "w", encoding="utf-8", newline="").write(data)
print("PATCH", name)
print("BUNDLE", os.path.basename(plain), os.path.getsize(plain))
print("INDEX_TAG", "zh-dialogue-patch" in h, "HASH_REF", "index-dyHaWIeK." in h)
