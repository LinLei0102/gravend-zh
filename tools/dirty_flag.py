# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "      if (queue.length) {"
add = "      sweepDirty = true;\n" + marker
assert marker in s
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("DIRTY_ON_MUTATION")
