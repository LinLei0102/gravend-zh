p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
old = """    if (lastSource.get(node) === raw) { stats.skipped++; return; }"""
new = """    if (lastSource.get(node) === raw) {
      var nt = tries.get(node) || 0;
      if (nt >= 5) { stats.skipped++; return; }
      tries.set(node, nt + 1);
    } else {
      tries.set(node, 0);
    }"""
assert old in s
s = s.replace(old, new)
s = s.replace("  var walked = new WeakSet();", "  var walked = new WeakSet();" + chr(10) + "  var tries = new WeakMap();", 1)
open(p, "w", encoding="utf-8").write(s)
print("RETRY_OK", "tries" in s)