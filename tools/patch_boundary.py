p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
if "BOUNDARY" in s: print("ALREADY"); raise SystemExit
old = "    var lead = raw.match(/^\\s*/)[0];\n    var trail = raw.match(/\\s*$/)[0];"
new = ("    var lead = raw.match(/^\\s*/)[0];\n"
       "    var trail = raw.match(/\\s*$/)[0];\n"
       "    // BOUNDARY: 中文与相邻中文节点之间不要空格\n"
       "    if (/[\\u4e00-\\u9fff]$/.test(out)) trail = \"\";\n"
       "    if (/^[\\u4e00-\\u9fff]/.test(out)) lead = \"\";")
assert old in s, "pattern missing"
s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("BOUNDARY_OK")