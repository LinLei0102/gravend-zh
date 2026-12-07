import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 900, height: 600 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(2500);
const res = await page.evaluate(async () => {
  const wrap = document.createElement("div");
  wrap.setAttribute("data-radix-popper-content-wrapper", "");
  const tip = document.createElement("div");
  tip.className = "z-[900009] max-w-xs w-max";
  tip.innerHTML = '<div class="space-y-1"><div class="font-semibold">闪避</div><span>Evasion gives a chance to dodge physical enemy attacks. Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely. Stronger (high-tier) enemies are much harder to dodge, and dodge chance is always between <span class="tabular-nums" tabindex="-1">5</span>% and <span class="tabular-nums" tabindex="-1">95</span>%.  <strong class="font-semibold text-ink-butter">注意：</strong>部分攻击是「精准」的，无法闪避。</span></div>';
  wrap.appendChild(tip); document.body.appendChild(wrap);
  await new Promise(r => setTimeout(r, 2000));
  const span = tip.querySelector("span");
  const t = span.textContent;
  const idx = t.search(/[\u4e00-\u9fff]/);
  return {
    spanText: t.slice(0, 60),
    len: t.length,
    kids: span.querySelectorAll("*").length,
    idx,
    headLen: idx > 0 ? t.slice(0, idx).trim().length : -1,
    translated: idx > 0 ? window.__zhTranslate(t.slice(0, idx).trim()) : null,
    current: span.textContent.slice(0, 60)
  };
});
console.log(JSON.stringify(res).slice(0, 900));
await browser.close();
