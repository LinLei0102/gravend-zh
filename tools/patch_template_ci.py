p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
old = """  function translate(raw) {
    var t = raw.trim();
    if (!t || CJK.test(t)) return null;
    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }"""
new = """  var LOWER = {};
  for (var lk in EXACT) { if (!(lk.toLowerCase() in LOWER)) LOWER[lk.toLowerCase()] = EXACT[lk]; }

  function translate(raw) {
    var t = raw.trim();
    if (!t || CJK.test(t)) return null;
    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }"""
if old in s:
    s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s)
    print("TEMPLATE_PATCHED")
else:
    print("PATTERN_MISS")
