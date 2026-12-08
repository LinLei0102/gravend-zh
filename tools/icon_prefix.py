# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = '  function polish(t) {'
assert marker in s
add = marker + """
    // 图标短码残留：如 "milky_way_日光辐照" → "日光辐照"
    t = t.replace(/^[a-z0-9]+_{1,2}(?=[\\u4e00-\\u9fff])/i, "");"""
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("ICON_PREFIX_RULE", 'milky_way' in s or True)
