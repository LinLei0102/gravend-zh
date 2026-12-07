/* Gravend 中文补丁：JSX 硬编码文案层
 * 只做精确整串替换，不改结构、不碰 canvas、不碰数据层。
 * 仅在 gravend.locale === "zh-Hans" 时生效。
 */
(function () {
  var KEY = "gravend.locale";
  var enabled = false;
  try { enabled = window.localStorage.getItem(KEY) === "zh-Hans"; } catch (e) { enabled = false; }
  if (!enabled) return;

  var MAP = {
    "Settings": "设置",
    "Controls": "操作",
    "Join the Gravend Discord": "加入 Gravend 的 Discord",
    "Join the Discord": "加入 Discord",
    "View Gravend on Steam": "在 Steam 上查看 Gravend"
  };
  var ATTRS = ["aria-label", "title", "placeholder"];

  function swapText(node) {
    var raw = node.nodeValue;
    if (!raw) return;
    var t = raw.trim();
    if (!t || !MAP[t]) return;
    var lead = raw.match(/^\s*/)[0];
    var trail = raw.match(/\s*$/)[0];
    node.nodeValue = lead + MAP[t] + trail;
  }

  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { swapText(root); return; }
    if (root.nodeType !== 1) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var n;
    while ((n = w.nextNode())) swapText(n);
    var els = root.querySelectorAll ? root.querySelectorAll("[aria-label],[title],[placeholder]") : [];
    for (var i = 0; i < els.length; i++) {
      for (var j = 0; j < ATTRS.length; j++) {
        var v = els[i].getAttribute(ATTRS[j]);
        if (v && MAP[v.trim()]) els[i].setAttribute(ATTRS[j], MAP[v.trim()]);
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
