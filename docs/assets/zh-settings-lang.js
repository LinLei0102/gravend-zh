/* Gravend 中文补丁：把语言切换放进设置面板
 * 原生按钮被 devMode 藏住，且设置面板里没有第二入口。
 * 这里在设置面板左侧分类导航末尾克隆一个同款按钮，点击写 localStorage 并 reload。
 * 不依赖语言状态：中英文模式下都可用（用于来回切）。
 */
(function () {
  var KEY = "gravend.locale";
  var MARK = "data-zh-lang-switch";
  function cur() {
    try { return window.localStorage.getItem(KEY) === "zh-Hans" ? "zh-Hans" : "en"; } catch (e) { return "en"; }
  }
  function label() {
    return cur() === "zh-Hans" ? "语言：英文" : "Language: 中文";
  }
  function toggle() {
    var next = cur() === "zh-Hans" ? "en" : "zh-Hans";
    try {
      window.localStorage.setItem(KEY, next);
      if (next === "en") window.localStorage.setItem("gravend.zh.disabled", "1");
      else window.localStorage.removeItem("gravend.zh.disabled");
    } catch (e) {}
    window.location.reload();
  }
  function style(btn) {
    btn.style.marginTop = "8px";
    btn.style.width = "100%";
    btn.style.textAlign = "left";
    btn.style.fontSize = "11px";
    btn.style.letterSpacing = "0.06em";
    btn.style.opacity = "0.9";
  }
  function inject() {
    var nav = document.querySelector('nav[data-settings-categories="true"]');
    if (!nav) return;
    if (nav.querySelector("[" + MARK + "]")) {
      var old = nav.querySelector("[" + MARK + "]");
      if (old.textContent !== label()) old.textContent = label();
      return;
    }
    var btns = nav.querySelectorAll("button");
    if (!btns.length) return;
    var proto = btns[btns.length - 1];
    var btn = proto.cloneNode(true);
    btn.removeAttribute("aria-current");
    btn.setAttribute(MARK, "1");
    btn.setAttribute("type", "button");
    btn.textContent = label();
    style(btn);
    btn.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); toggle(); });
    nav.appendChild(btn);
  }
  var pending = null;
  function schedule() {
    if (pending) return;
    pending = setTimeout(function () { pending = null; inject(); }, 30);
  }
  function boot() {
    inject();
    var mo = new MutationObserver(schedule);
    mo.observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
