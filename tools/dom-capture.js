/* Gravend 汉化诊断 —— 在游戏页面按 F12 → Console 粘贴运行
 * 运行后 5 秒内把鼠标移到「防御」卡片上，等提示框出现。
 * 结束后会打印一段 JSON，把它整段发我即可。
 */
(function () {
  var seen = new WeakSet(), out = [];
  function push(el, why) {
    if (!el || el.nodeType !== 1 || seen.has(el)) return;
    seen.add(el);
    var t = (el.textContent || "").trim();
    if (!t || !/[A-Za-z]{3,}/.test(t) || t.length < 6) return;
    var chain = [], p = el;
    for (var i = 0; i < 4 && p && p.tagName; i++) {
      chain.push(p.tagName.toLowerCase() + (typeof p.className === "string" && p.className ? "." + p.className.trim().split(/\s+/).slice(0, 3).join(".") : ""));
      p = p.parentElement;
    }
    out.push({ why: why, tag: el.tagName.toLowerCase(), cls: typeof el.className === "string" ? el.className.slice(0, 200) : "", html: el.outerHTML.slice(0, 600), text: t.slice(0, 260), chain: chain });
  }
  var mo = new MutationObserver(function (muts) {
    muts.forEach(function (m) {
      Array.prototype.forEach.call(m.addedNodes, function (n) {
        if (n.nodeType === 1) { push(n, "added"); if (n.querySelectorAll) Array.prototype.forEach.call(n.querySelectorAll("*"), function (x) { push(x, "child"); }); }
      });
    });
  });
  mo.observe(document.documentElement, { childList: true, subtree: true });
  console.log("已开始抓取，5 秒内把鼠标移到「防御」卡片上…");
  setTimeout(function () {
    mo.disconnect();
    Array.prototype.forEach.call(document.querySelectorAll('[class*="900009"]'), function (e) { push(e, "tooltip-by-class"); });
    var kids = document.body.children;
    for (var i = Math.max(0, kids.length - 4); i < kids.length; i++) push(kids[i], "body-tail");
    console.log("CAPTURED " + out.length + " —— 复制下面这段 JSON 发我：");
    console.log(JSON.stringify(out, null, 1));
    window.__domCapture = out;
  }, 5000);
})();
