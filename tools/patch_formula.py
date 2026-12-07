p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
if "isFormula" in s: print("ALREADY"); raise SystemExit
helper = "  var STATS = /\\b(DMG|STR|STA|MAG|AGI|MDEF|DEF|HP|MP)\\b/g;\n"
helper += "  function isFormula(t) { if (!/^[A-Za-z0-9 ×+\\-=*/^().,]+$/.test(t)) return false; var m = t.match(STATS); return !!(m && m.length >= 2); }\n\n"
s = s.replace("  function translate(raw) {", helper + "  function translate(raw) {", 1)
old = "    var hit = EXACT[t];"
new = "    if (isFormula(t)) { stats.template++; return words(t); }\n    var hit = EXACT[t];"
assert old in s
s = s.replace(old, new, 1)
open(p, "w", encoding="utf-8").write(s)
print("FORMULA_OK")