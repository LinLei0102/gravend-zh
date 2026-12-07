# -*- coding: utf-8 -*-
import io, re, glob, os
BASE = r"D:/自制产物/Gravend 汉化"
# 1) index.html: 去掉遗留脚本
p = os.path.join(BASE, "dist/index.html")
h = io.open(p, encoding="utf-8").read()
before = h
h = h.replace('<script src="/assets/zh-dom-patch.js?v=1796588614"></script>', '')
h = h.replace('<script src="/assets/zh-settings-lang.js?v=1796588614"></script>', '')
if h != before:
    io.open(p, "w", encoding="utf-8", newline="").write(h)
print("INDEX_LEGACY_REMOVED", h != before, "zh-dom-patch" in h, "zh-settings-lang" in h)

# 2) bundle: 屏蔽弹窗 onFinished 引发的 reload
b = max(glob.glob(BASE + "/dist/assets/index-dyHaWIeK.*.js"), key=os.path.getmtime)
s = io.open(b, encoding="utf-8").read()
target = "onFinished:()=>{f(!1),window.location.reload()}"
n = s.count(target)
s2 = s.replace(target, 'onFinished:()=>{f(!1),console.warn("[zh] blocked modal reload")}')
io.open(b, "w", encoding="utf-8", newline="").write(s2)
print("MODAL_RELOAD_PATCHED", n, "size", len(s2))
