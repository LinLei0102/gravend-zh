# -*- coding: utf-8 -*-
import io, re, glob, os
BASE = r"D:/自制产物/Gravend 汉化"
pat = re.compile(r"([A-Za-z_$][A-Za-z0-9_$]*)\.isInteractive\(\)")
total = 0
for p in glob.glob(BASE + "/dist/assets/*.js"):
    s = io.open(p, encoding="utf-8", errors="replace").read()
    if ".isInteractive()" not in s:
        continue
    n = len(pat.findall(s))
    s2 = pat.sub(lambda m: '(typeof %s.isInteractive==="function"?%s.isInteractive():!1)' % (m.group(1), m.group(1)), s)
    io.open(p, "w", encoding="utf-8", newline="").write(s2)
    print("PATCHED", os.path.basename(p), n)
    total += n
print("TOTAL", total)
