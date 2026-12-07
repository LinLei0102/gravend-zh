import os, shutil, re
BASE = r"D:/自制产物/Gravend 汉化"
src = os.path.join(BASE, "dist")
for name, drop in [("dist_t1", ["zh-dialogue-patch.js"]), ("dist_t2", ["zh-dialogue-patch.js", "zh-dom-patch.js", "zh-settings-lang.js"])]:
    dst = os.path.join(BASE, name)
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    p = os.path.join(dst, "index.html")
    s = open(p, encoding="utf-8").read()
    for f in drop:
        s = re.sub(r'\s*<script src="/assets/' + re.escape(f) + r'"></script>', "", s)
    open(p, "w", encoding="utf-8", newline="").write(s)
    print(name, "dropped", drop, "| scripts left:", len(re.findall(r"<script", s)))
