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
  const tip = document.createElement("div");
  tip.className = "z-[900009] max-w-xs w-max";
  tip.innerHTML = '<div class="space-y-1"><div class="font-semibold">闪避</div><span>Evasion gives a chance to dodge physical enemy attacks. Higher EVA, slower enemy attacks, and weaker (low-tier) foes make dodging more likely. Stronger (high-tier) enemies are much harder to dodge, and dodge chance is always between <span class="tabular-nums">5</span>% and <span class="tabular-nums">95</span>%.  <strong>注意：</strong>部分攻击是「精准」的，无法闪避。</span></div>';
  const t0 = performance.now();
  document.body.appendChild(tip);
  let elapsed = -1;
  for (let i = 0; i < 40; i++) {
    await new Promise(r => setTimeout(r, 25));
    if (/[\u4e00-\u9fff]/.test(tip.innerText.split("\n")[1] || "")) { elapsed = Math.round(performance.now() - t0); break; }
  }
  return { elapsedMs: elapsed, text: tip.innerText.slice(0, 60) };
});
console.log(JSON.stringify(res).slice(0, 500));
await browser.close();
