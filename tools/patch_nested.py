p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()

helper = """  function fillWith(c, m) {
    var vals = [m[0]];
    for (var i = 1; i < m.length; i++) {
      var g = m[i];
      var gl = EXACT[g.trim()] || LOWER[g.trim().toLowerCase()];
      vals.push(gl !== undefined ? gl : g);
    }
    return fill(c.zh, c.keys, vals);
  }

"""
s = s.replace("  function translate(raw) {", helper + "  function translate(raw) {", 1)
s = s.replace("fill(compiled[q].zh, compiled[q].keys, mm)", "fillWith(compiled[q], mm)")
s = s.replace("fill(compiled[i].zh, compiled[i].keys, m)", "fillWith(compiled[i], m)")
s = s.replace("fill(compiled[k1].zh, compiled[k1].keys, m1)", "fillWith(compiled[k1], m1)")
open(p, "w", encoding="utf-8").write(s)
print("NESTED_OK", "fillWith" in s)