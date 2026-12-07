# -*- coding: utf-8 -*-
import os, re, time, hashlib, glob
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
idx = os.path.join(DIST, "index.html")
src = open(idx, encoding="utf-8").read()
stamp = str(int(time.time()))
# 找出现有补丁脚本引用
pat = re.compile(r'assets/(zh-dialogue-patch)(?:\.[0-9a-f]+)?\.js(\?v=\d+)?')
def repl(m):
    return "assets/%s.%s.js?v=%s" % (m.group(1), stamp, stamp)
new = pat.sub(repl, src)
open(idx, "w", encoding="utf-8").write(new)
# 生成带哈希的新文件（内容哈希，重复构建相同内容可复用）
base = os.path.join(DIST, "assets", "zh-dialogue-patch.js")
data = open(base, "rb").read()
h = hashlib.sha256(data).hexdigest()[:10]
out = os.path.join(DIST, "assets", "zh-dialogue-patch.%s.js" % stamp)
open(out, "wb").write(data)
print("WROTE", os.path.basename(out), "BYTES", len(data), "SHA", h)
# 清理旧的带时间戳副本，只留最新
for f in glob.glob(os.path.join(DIST, "assets", "zh-dialogue-patch.*.js")):
    if not f.endswith("zh-dialogue-patch.%s.js" % stamp):
        try: os.remove(f)
        except OSError: pass
print("INDEX_REFS", re.findall(r'assets/zh-[a-z\-\.0-9]+\.js\?v=\d+', new)[:4])
