# -*- coding: utf-8 -*-
import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
before = s.count("魔像（$1）")
s = re.sub(r"\s*\[/Golem \\\(\(\[A-Za-z \]\+\)\\\)/g, \"魔像（\$1）\"\],", "", s)
io.open(p, "w", encoding="utf-8").write(s)
print("REMOVED", before - s.count("魔像（$1）"))
