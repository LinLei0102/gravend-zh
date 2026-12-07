p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
if "CJKSPACE" in s: print("ALREADY"); raise SystemExit
old = "    var lead = raw.match(/^\\s*/)[0];"
new = ("    out = out.replace(/([\\u4e00-\\u9fff]) +([\\u4e00-\\u9fff])/g, \"$1$2\");\n"
       "    var lead = raw.match(/^\\s*/)[0];")
assert old in s
s = s.replace(old, new, 1)
s = s.replace("  var CJK = /[\\u4e00-\\u9fff]/;", "  var CJK = /[\\u4e00-\\u9fff]/; // CJKSPACE guard", 1)
open(p, "w", encoding="utf-8").write(s)
print("SPACE_OK")