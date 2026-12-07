# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
old = """  function cooling(el, ms) {
    var now = Date.now();
    var last = passStamp.get(el) || 0;
    if (now - last < ms) return true;
    passStamp.set(el, now);
    return false;
  }"""
new = """  var cooledOnce = new WeakSet();
  function cooling(el, ms) {
    var now = Date.now();
    if (!cooledOnce.has(el)) {
      cooledOnce.add(el);
      passStamp.set(el, now);
      return false;                 // 首次出现立即处理，不做冷却
    }
    var last = passStamp.get(el) || 0;
    if (now - last < ms) return true;
    passStamp.set(el, now);
    return false;
  }"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("if (queue.length <= 4)", "if (queue.length <= 12)", 1)
io.open(p, "w", encoding="utf-8").write(s)
print("OK")
