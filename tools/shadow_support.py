# -*- coding: utf-8 -*-
import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()

HELPERS = '''
  var ROOTS = [];
  var moHandler = null;
  function scanShadows(root) {
    var els;
    try { els = root.querySelectorAll ? root.querySelectorAll("*") : []; } catch (e) { return; }
    for (var i = 0; i < els.length; i++) {
      var sr = els[i].shadowRoot;
      if (sr) registerRoot(sr);
    }
  }
  function registerRoot(r) {
    if (!r || ROOTS.indexOf(r) >= 0) return false;
    ROOTS.push(r);
    scanShadows(r);
    if (moHandler) {
      try { new MutationObserver(moHandler).observe(r, { childList: true, subtree: true, characterData: true }); } catch (e) {}
    }
    return true;
  }
  try {
    var _attachShadow = Element.prototype.attachShadow;
    Element.prototype.attachShadow = function () {
      var sr = _attachShadow.apply(this, arguments);
      try { if (registerRoot(sr)) { push(this); schedule(); } } catch (e) {}
      return sr;
    };
  } catch (e) {}

'''
anchor = "  window.__zhPatchVersion"  # placeholder not here; use stats line
m = re.search(r"  var stats = \{[\s\S]*?\};\n", s)
assert m, "stats block not found"
s = s[:m.end()] + HELPERS + s[m.end():]

# sweep: 遍历所有 root
old_sweep = """  function sweep() {
    if (!document.body) return;
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
    var list = [], n;
    while ((n = w.nextNode())) {
      var v = n.nodeValue;
      if (v && /[A-Za-z]{3,}/.test(v)) list.push(n);
    }
    if (!list.length) return;
    var batch = 300;
    for (var i = 0; i < batch && i < list.length; i++) {
      swapText(list[(sweepAt + i) % list.length]);
    }
    sweepAt = (sweepAt + batch) % list.length;
  }"""
new_sweep = """  function allTextNodes() {
    var list = [];
    for (var r = 0; r < ROOTS.length; r++) {
      try {
        var w = document.createTreeWalker(ROOTS[r], NodeFilter.SHOW_TEXT, null), n;
        while ((n = w.nextNode())) list.push(n);
      } catch (e) {}
    }
    return list;
  }

  function sweep() {
    var list = [], all = allTextNodes();
    for (var j = 0; j < all.length; j++) {
      var v = all[j].nodeValue;
      if (v && /[A-Za-z]{3,}/.test(v)) list.push(all[j]);
    }
    if (!list.length) return;
    var batch = 300;
    for (var i = 0; i < batch && i < list.length; i++) {
      swapText(list[(sweepAt + i) % list.length]);
    }
    sweepAt = (sweepAt + batch) % list.length;
  }"""
assert old_sweep in s, "sweep block not found"
s = s.replace(old_sweep, new_sweep, 1)

# __zhForce / __zhMissed 全 root
s = s.replace("""    var lim = limit || 8, out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode()) && out.length < lim) {""",
"""    var lim = limit || 8, out = [], nodes = allTextNodes();
    for (var qi = 0; qi < nodes.length && out.length < lim; qi++) {
      var n = nodes[qi];""")
s = s.replace("""      var v = (n.nodeValue || "").trim();
      if (!v || !/[A-Za-z]{2,}/.test(v)) continue;
      var tr = translate(v);
      if (tr && tr !== v) out.push({ text: v.slice(0, 60), would: String(tr).slice(0, 40) });
    }""",
"""      var v = (n.nodeValue || "").trim();
      if (!v || !/[A-Za-z]{2,}/.test(v)) continue;
      var tr = translate(v);
      if (tr && tr !== v) out.push({ text: v.slice(0, 60), would: String(tr).slice(0, 40) });
    }""")
s = s.replace("""    var changed = 0, seen = 0, w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) {
      seen++;""",
"""    var changed = 0, seen = 0, nodes = allTextNodes();
    for (var qi = 0; qi < nodes.length; qi++) {
      var n = nodes[qi];
      seen++;""")

# observer 注册改为多 root
s = s.replace("""    push(document.body);
    schedule();
    if (!sweepTimer) sweepTimer = setInterval(sweep, 3000);
    var mo = new MutationObserver(function (muts) {""",
"""    push(document.body);
    schedule();
    if (!sweepTimer) sweepTimer = setInterval(sweep, 3000);
    moHandler = function (muts) {""")
s = s.replace("""      if (queue.length) schedule();
    });
    mo.observe(document.documentElement, { childList: true, subtree: true, characterData: true });""",
"""      if (queue.length) schedule();
    };
    registerRoot(document);
    scanShadows(document);""")

# flush 支持 ShadowRoot
s = s.replace("""      var root = work[i];
      if (!root.isConnected) continue;""",
"""      var root = work[i];
      if (root.nodeType === 11) { if (!root.host || !root.host.isConnected) continue; }
      else if (!root.isConnected) continue;""")

io.open(p, "w", encoding="utf-8").write(s)
print("SHADOW_SUPPORT_APPLIED", s.count("allTextNodes"), s.count("registerRoot"))
