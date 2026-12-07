// ==UserScript==
// @name         Gravend 汉化 · DOM 抓取悬浮窗
// @namespace    gravend-zh
// @version      1.0
// @description  悬浮窗实时抓取页面新增元素的真实 DOM（含 portal 弹层），一键复制 JSON，用于排查汉化漏翻
// @match        http://127.0.0.1:8900/*
// @match        http://localhost:8900/*
// @match        https://www.gravend.net/*
// @run-at       document-idle
// @grant        none
// ==/UserScript==

(function () {
  "use strict";
  var MAX = 30;
  var seen = new WeakSet();
  var list = [];
  var auto = true;
  var mo = null;

  /* ---------- 面板骨架 ---------- */
  var box = document.createElement("div");
  box.id = "zh-dom-inspector";
  box.style.cssText = [
    "position:fixed", "right:16px", "bottom:16px", "width:380px", "max-height:60vh",
    "display:flex", "flex-direction:column", "z-index:2147483647",
    "background:#12111a", "color:#e8e4d8", "border:1px solid #3d5c5a", "border-radius:10px",
    "box-shadow:0 10px 30px rgba(0,0,0,.55)", "font:12px/1.5 ui-monospace,Consolas,monospace",
    "overflow:hidden"
  ].join(";");

  var bar = document.createElement("div");
  bar.style.cssText = "display:flex;align-items:center;gap:6px;padding:6px 8px;background:#1b1a24;cursor:move;user-select:none";
  bar.innerHTML = '<b style="color:#d9c37a">DOM 抓取</b><span id="zhdi-count" style="opacity:.65">0</span>';
  var spacer = document.createElement("span");
  spacer.style.cssText = "flex:1";
  bar.appendChild(spacer);

  function mkBtn(text, fn, bg) {
    var b = document.createElement("button");
    b.textContent = text;
    b.style.cssText = "font:inherit;padding:2px 8px;border-radius:6px;border:1px solid #3d5c5a;background:" + (bg || "#243033") + ";color:#e8e4d8;cursor:pointer";
    b.addEventListener("click", fn);
    return b;
  }

  var btnAuto = mkBtn("暂停", function () {
    auto = !auto;
    btnAuto.textContent = auto ? "暂停" : "继续";
    if (auto) attach(); else detach();
  });
  var btnCopy = mkBtn("复制", function () {
    var txt = JSON.stringify(list.slice(0, 12), null, 1);
    copy(txt);
    flash("已复制 " + Math.min(list.length, 12) + " 条");
  }, "#2f4a3f");
  var btnClear = mkBtn("清空", function () { list = []; seen = new WeakSet(); render(); });
  var btnMin = mkBtn("—", function () { body.style.display = body.style.display === "none" ? "flex" : "none"; });
  [btnAuto, btnCopy, btnClear, btnMin].forEach(function (b) { bar.appendChild(b); });

  var body = document.createElement("div");
  body.style.cssText = "display:flex;flex-direction:column;gap:4px;padding:6px;overflow:auto;max-height:calc(60vh - 34px)";

  var hint = document.createElement("div");
  hint.style.cssText = "opacity:.6;padding:2px 4px";
  hint.textContent = "把鼠标移到要检查的元素上（如属性卡的「防御」），条目会自动出现在下面。";

  var ta = document.createElement("textarea");
  ta.readOnly = true;
  ta.style.cssText = "width:100%;height:150px;resize:vertical;background:#0d0c12;color:#cfe3d6;border:1px solid #2c3a3d;border-radius:6px;padding:6px;font:inherit";

  body.appendChild(hint);
  body.appendChild(ta);
  box.appendChild(bar);
  box.appendChild(body);
  document.documentElement.appendChild(box);

  /* ---------- 拖动 ---------- */
  (function drag() {
    var sx = 0, sy = 0, ox = 0, oy = 0, on = false;
    bar.addEventListener("mousedown", function (e) {
      on = true; sx = e.clientX; sy = e.clientY;
      var r = box.getBoundingClientRect(); ox = r.left; oy = r.top;
      box.style.right = "auto"; box.style.bottom = "auto";
      box.style.left = ox + "px"; box.style.top = oy + "px";
      e.preventDefault();
    });
    window.addEventListener("mousemove", function (e) {
      if (!on) return;
      box.style.left = (ox + e.clientX - sx) + "px";
      box.style.top = (oy + e.clientY - sy) + "px";
    });
    window.addEventListener("mouseup", function () { on = false; });
  })();

  /* ---------- 抓取 ---------- */
  function interesting(el) {
    if (!el || el.nodeType !== 1) return false;
    if (el.id === "zh-dom-inspector" || el.closest("#zh-dom-inspector")) return false;
    var t = (el.textContent || "").trim();
    if (!t || t.length < 6 || t.length > 260) return false;      // 大容器直接跳过
    if (!/[A-Za-z]{3,}/.test(t)) return false;
    if (el.querySelectorAll("*").length > 12) return false;       // 只留叶子/小容器
    return true;
  }

  function chainOf(el) {
    var arr = [], p = el;
    for (var i = 0; i < 4 && p && p.tagName; i++) {
      var cls = (typeof p.className === "string" && p.className) ? "." + p.className.trim().split(/\s+/).slice(0, 3).join(".") : "";
      arr.push(p.tagName.toLowerCase() + cls);
      p = p.parentElement;
    }
    return arr;
  }

  function add(el, why) {
    if (!interesting(el) || seen.has(el)) return;
    seen.add(el);
    var t = (el.textContent || "").trim();
    list.unshift({
      why: why,
      tag: el.tagName.toLowerCase(),
      cls: (typeof el.className === "string" ? el.className : "").slice(0, 160),
      html: el.outerHTML.slice(0, 700),
      text: t.slice(0, 300),
      chain: chainOf(el)
    });
    if (list.length > MAX) list.length = MAX;
    render();
  }

  function scan(root, why) {
    if (!root) return;
    if (root.nodeType === 1) { add(root, why); }
    var all = root.querySelectorAll ? root.querySelectorAll("*") : [];
    for (var i = 0; i < all.length; i++) add(all[i], why);
  }

  function attach() {
    if (mo) return;
    mo = new MutationObserver(function (muts) {
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        for (var j = 0; j < m.addedNodes.length; j++) {
          var n = m.addedNodes[j];
          if (n.nodeType === 1) scan(n, "added");
        }
      }
    });
    mo.observe(document.documentElement, { childList: true, subtree: true });
  }

  function detach() { if (mo) { mo.disconnect(); mo = null; } }

  /* 悬停时也抓一次（有些弹层复用节点、不触发 addedNodes） */
  var lastHover = null;
  document.addEventListener("mouseover", function (e) {
    lastHover = e.target;
    if (!auto) return;
    var p = e.target;
    for (var i = 0; i < 3 && p; i++) { add(p, "hover"); p = p.parentElement; }
  }, true);

  /* 兜底：提示框常用的 class 钩子 */
  setInterval(function () {
    if (!auto) return;
    var tips = document.querySelectorAll('[class*="900009"],[role="tooltip"]');
    for (var i = 0; i < tips.length; i++) add(tips[i], "tooltip");
  }, 700);

  /* ---------- 渲染 ---------- */
  function render() {
    document.getElementById("zhdi-count").textContent = list.length + " 条";
    ta.value = list.map(function (it, idx) {
      return "#" + idx + " " + it.tag + (it.cls ? "." + it.cls.split(/\s+/)[0] : "") +
        "\n  chain: " + it.chain.join(" < ") +
        "\n  text : " + it.text.replace(/\n/g, " ") +
        "\n  html : " + it.html.replace(/\n/g, " ") + "\n";
    }).join("\n");
  }

  function copy(txt) {
    try { navigator.clipboard.writeText(txt); }
    catch (e) {
      var t = document.createElement("textarea");
      t.value = txt; document.body.appendChild(t); t.select(); document.execCommand("copy"); t.remove();
    }
  }

  function flash(msg) {
    hint.textContent = msg;
    hint.style.color = "#9fd6a5";
    setTimeout(function () { hint.style.color = ""; hint.textContent = "把鼠标移到要检查的元素上（如属性卡的「防御」），条目会自动出现在下面。"; }, 1800);
  }

  attach();
  window.__zhdi = { add: add, scan: scan, list: list, box: box, render: render };
  console.log("[zh-dom-inspector] 已加载，右下角悬浮窗");
})();
