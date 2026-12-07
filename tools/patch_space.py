p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
old = "    return changed ? out : null;"
new = "    if (changed) { out = out.replace(/[\\u4e00-\\u9fff] +[\\u4e00-\\u9fff]/g, function (m) { return m.replace(/ /g, \"\"); }); }" + chr(10) + "    return changed ? out : null;"
assert old in s
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("OK")