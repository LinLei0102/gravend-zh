# -*- coding: utf-8 -*-
import io, os, re, shutil, glob
BASE = r"D:/自制产物/Gravend 汉化"
DIST = os.path.join(BASE, "dist")
DOCS = os.path.join(BASE, "docs")
if os.path.isdir(DOCS):
    shutil.rmtree(DOCS)
shutil.copytree(DIST, DOCS)
idx = os.path.join(DOCS, "index.html")
h = io.open(idx, encoding="utf-8").read()
h = h.replace('src="/assets/', 'src="assets/').replace('href="/assets/', 'href="assets/')
h = h.replace('href="/manifest.webmanifest"', 'href="manifest.webmanifest"')
h = re.sub(r'href="/(pwa-[^"]+)"', r'href="\1"', h)
h = re.sub(r'href="/(favicon\.ico)"', r'href="\1"', h)
h = h.replace('src="/assets/zh-dialogue-patch', 'src="assets/zh-dialogue-patch')
io.open(idx, "w", encoding="utf-8", newline="").write(h)
# 删掉未打版本号的补丁副本（index.html 只引用带 stamp 的）
stamped = glob.glob(os.path.join(DOCS, "assets", "zh-dialogue-patch.*.js"))
plain = os.path.join(DOCS, "assets", "zh-dialogue-patch.js")
if stamped and os.path.exists(plain):
    os.remove(plain)

# SPA 回退
io.open(os.path.join(DOCS, "404.html"), "w", encoding="utf-8", newline="").write(h)
# 关闭 Jekyll
io.open(os.path.join(DOCS, ".nojekyll"), "w", encoding="utf-8").write("")
# 相对路径改写（GitHub Pages 子路径部署）
os.system('python "%s/tools/relpath.py"' % BASE)

print("DOCS_OK", os.path.isdir(DOCS))
print("ABS_LEFT", len(re.findall(r'="/', h)))
print("SIZE_MB", round(sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(DOCS) for f in fs) / 1048576, 1))
