p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
if "NORM" in s: print("ALREADY")
old = "  var LOWER = {};"
new = ("  var NORM = {};\n"
       "  for (var nk in EXACT) { if (nk.length > 20) { NORM[nk.replace(/\\s+/g, \" \").trim()] = EXACT[nk]; } }\n"
       "  var LOWER = {};")
assert old in s
s = s.replace(old, new, 1)
old2 = "    var ci = LOWER[t.toLowerCase()];"
new2 = ("    var nn = NORM[t.replace(/\\s+/g, \" \").trim()];\n"
        "    if (nn !== undefined) { stats.exact++; return nn; }\n"
        "    var ci = LOWER[t.toLowerCase()];")
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, "w", encoding="utf-8").write(s)
print("NORM_OK")