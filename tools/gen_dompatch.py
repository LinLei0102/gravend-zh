import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict.json"), encoding="utf-8"))
exact, tpl = {}, {}
for en, zh in d.items():
    names = re.findall(r"\{([A-Za-z0-9_]+)\}", en)
    if names:
        pat = "^"
        idx = 0
        for m in re.finditer(r"\{([A-Za-z0-9_]+)\}", en):
            pat += re.escape(en[idx:m.start()]) + "(.+?)"
            idx = m.end()
        pat += re.escape(en[idx:]) + "$"
        tpl[pat] = {"names": names, "zh": zh}
    else:
        exact[en] = zh
js = []
js.append(r"""/* Gravend 中文补丁：对话正文 DOM 兜底层
 * 引擎的 zh-Hans 覆盖只允许 topics:[{id,label}]，对话正文没有覆盖通道。
 * 这里用精确整串 + 占位符模板两级匹配，在 DOM 文本节点上做替换。
 * 只在 gravend.locale === "zh-Hans" 时生效；已含中文的节点直接跳过（幂等）。
 */
(function () {
  var KEY = "gravend.locale";
  try { if (window.localStorage.getItem(KEY) !== "zh-Hans") return; } catch (e) { return; }

  var EXACT = """)
js.append(json.dumps(exact, ensure_ascii=False))
js.append(";\n  var TEMPLATES = ")
js.append(json.dumps([[k, v["names"], v["zh"]] for k, v in tpl.items()], ensure_ascii=False))
js.append(r""";

  var CJK = /[一-鿿]/;
  var stats = { exact: 0, template: 0, nodes: 0 };
  window.__zhPatchStats = stats;

  var compiled = TEMPLATES.map(function (t) {
    var keys = t[1], zh = t[2];
    return { re: new RegExp(t[0]), keys: keys, zh: zh };
  });

  function fill(zh, keys, m) {
    var out = zh;
    for (var i = 0; i < keys.length; i++) {
      out = out.split("{" + keys[i] + "}").join(m[i + 1]);
    }
    return out;
  }

  function translate(raw) {
    var t = raw.trim();
    if (!t || CJK.test(t)) return null;
    var hit = EXACT[t];
    if (hit) { stats.exact++; return hit; }
    if (t.indexOf("{") < 0) {
      for (var i = 0; i < compiled.length; i++) {
        var m = compiled[i].re.exec(t);
        if (m) { stats.template++; return fill(compiled[i].zh, compiled[i].keys, m); }
      }
    }
    return null;
  }

  function swapText(node) {
    var raw = node.nodeValue;
    if (!raw) return;
    var out = translate(raw);
    if (out === null) return;
    var lead = raw.match(/^s*/)[0];
    var trail = raw.match(/s*$/)[0];
    node.nodeValue = lead + out + trail;
    stats.nodes++;
  }

  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { swapText(root); return; }
    if (root.nodeType !== 1) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var n;
    while ((n = w.nextNode())) swapText(n);
    var els = root.querySelectorAll ? root.querySelectorAll("[title],[aria-label],[placeholder]") : [];
    for (var i = 0; i < els.length; i++) {
      var at = ["title", "aria-label", "placeholder"];
      for (var j = 0; j < at.length; j++) {
        var v = els[i].getAttribute(at[j]);
        if (!v) continue;
        var o = translate(v);
        if (o !== null) els[i].setAttribute(at[j], o);
      }
    }
  }

  function boot() {
    walk(document.body);
    var mo = new MutationObserver(function (muts) {
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        if (m.type === "characterData") swapText(m.target);
        else for (var k = 0; k < m.addedNodes.length; k++) walk(m.addedNodes[k]);
      }
    });
    mo.observe(document.body, { childList: true, subtree: true, characterData: true });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
""")
src = "".join(js)
out = os.path.join(BASE, "dist/assets/zh-dialogue-patch.js")
open(out, "w", encoding="utf-8", newline="").write(src)
print("WROTE", out, len(src), "exact", len(exact), "templates", len(tpl))
