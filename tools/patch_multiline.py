p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
old = '''    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }'''
new = '''    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }
    if (t.indexOf("\\n") >= 0) {
      var lines = t.split("\\n"), out = [], okAll = true;
      for (var L = 0; L < lines.length; L++) {
        var one = lines[L], s1 = one.trim();
        if (!s1) { out.push(one); continue; }
        var x1 = EXACT[s1] || LOWER[s1.toLowerCase()];
        if (x1 === undefined) {
          var hitT = null;
          for (var k1 = 0; k1 < compiled.length; k1++) {
            var m1 = compiled[k1].re.exec(s1);
            if (m1) { hitT = fill(compiled[k1].zh, compiled[k1].keys, m1); break; }
          }
          if (hitT === null) { okAll = false; break; }
          out.push(hitT);
        } else {
          out.push(x1);
        }
      }
      if (okAll) { stats.exact++; return out.join("\\n"); }
    }'''
assert old in s
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("MULTILINE_PATCHED")
