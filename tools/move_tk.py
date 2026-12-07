import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
start = s.index("      var tk = t.replace(")
endm = "      if (tk !== t) { stats.exact++; return tk; }"
end = s.index(endm) + len(endm)
block = s[start:end]
s2 = s[:start] + s[end:]
block = block.replace("\n", "\n", 1)
anchor = "      return null;\n    }\n    if (isFormula(t))"
i = s2.index(anchor)
s2 = s2[:i] + block + "\n" + s2[i:]
io.open(p, "w", encoding="utf-8").write(s2)
print("MOVED_BLOCK_CHARS", len(block), "OK")
