# -*- coding: utf-8 -*-
import io, os
BASE = r"D:/自制产物/Gravend 汉化"
b = os.path.join(BASE, "dist/assets/index-dyHaWIeK.js")
s = io.open(b, encoding="utf-8").read()
t = "onFinished:()=>{f(!1),window.location.reload()}"
n = s.count(t)
if n:
    s = s.replace(t, 'onFinished:()=>{f(!1),console.warn("[zh] blocked modal reload")}')
    io.open(b, "w", encoding="utf-8", newline="").write(s)
print("BLOCKED_AGAIN", n)
