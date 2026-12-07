p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
if "WORDMAP" in s:
    print("ALREADY"); raise SystemExit
helper = "  var WORDMAP = { DMG: \"伤害\", STR: \"力量\", STA: \"耐力\", MAG: \"魔力\", AGI: \"敏捷\", DEF: \"防御\", MDEF: \"魔法防御\", HP: \"生命\", MP: \"魔力\" };\n"
helper += "  function words(t) {\n"
helper += "    return t.replace(/[A-Z]{2,4}/g, function (m) { return WORDMAP[m] || m; });\n"
helper += "  }\n\n"
s = s.replace("  function fillWith(c, m) {", helper + "  function fillWith(c, m) {", 1)
old_fill = "    return fill(c.zh, c.keys, vals);"
assert old_fill in s
s = s.replace(old_fill, "    return words(fill(c.zh, c.keys, vals));")
open(p, "w", encoding="utf-8").write(s)
print("ENGINE_OK")