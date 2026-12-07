# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
old = """    setInterval(function () {
      var list = document.querySelectorAll(TIP_SEL);"""
new = """    setInterval(function () {
      var list = [];
      for (var ri = 0; ri < ROOTS.length; ri++) {
        try { var q2 = ROOTS[ri].querySelectorAll(TIP_SEL); for (var qi2 = 0; qi2 < q2.length; qi2++) list.push(q2[qi2]); } catch (e) {}
      }"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("""      for (var i = 0; i < list.length; i++) {
        tipPass(list[i]);""", """      for (var i = 0; i < list.length && i < 40; i++) {
        tipPass(list[i]);""", 1)
io.open(p, "w", encoding="utf-8").write(s)
print("TIP_ROOTS_OK")
