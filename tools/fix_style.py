# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
old_mono = """      var plan = [], cursor = 0, ok = true, last = -1, mono = true;
      for (var g0 = 0; g0 < inl.length; g0++) {
        var tk0 = (inl[g0].textContent || "").trim();
        var ap = tk0 ? out.indexOf(tk0) : -1;
        if (ap < 0 && tk0) ap = out.indexOf(tk0.slice(0, 2));
        if (ap < 0 || ap < last) mono = false;
        if (ap >= 0) last = ap;
      }
      if (!mono) { setTextInPlace(el, out); return; }"""
new_mono = """      var pre_ok = true;
      for (var g0 = 0; g0 < inl.length; g0++) {
        var tk0 = (inl[g0].textContent || "").trim();
        var z0 = EXACT[tk0] || LOWER[tk0.toLowerCase()] || tk0;
        if (tk0 && out.indexOf(z0) < 0 && out.indexOf(tk0) < 0) { pre_ok = false; break; }
      }
      if (!pre_ok) { setTextInPlace(el, out); return; }"""
assert old_mono in s
s = s.replace(old_mono, new_mono, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("PATCHED")
