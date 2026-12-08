# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "    var nrm = normLookup(t);"
add = """    // 「你有 + 英文」的半译态
    var yh = t.match(/^你有\\s*([A-Z][\\s\\S]*)$/);
    if (yh) { var yhr = translate(yh[1]); if (yhr) return "你" + yhr; }
""" + marker
assert marker in s
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("YOUHAVE_RULE_OK")
