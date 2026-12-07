import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1500, height: 950 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3000);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(3000);
await page.getByRole("button", { name: /携此自我前行/ }).first().click().catch(() => {});
for (let i = 0; i < 20; i++) {
  await page.waitForTimeout(900);
  const ok = await page.evaluate(() => [...document.querySelectorAll("button")].some(b => b.innerText.trim() === "角色"));
  if (ok) break;
  await page.evaluate(() => { const b = document.querySelector("button"); if (b) b.click(); });
}
const res = await page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (t.length < 4 || !/[A-Za-z]{3,}/.test(t)) continue;
    if (/^[\d\s.,%+\-–—/×x]+$/.test(t)) continue;
    const p = n.parentElement;
    if (p && p.closest("#zh-dom-inspector")) continue;
    out.add(t.slice(0, 90));
  }
  return [...out].slice(0, 50);
});
console.log("INGAME_REMAINING", res.length);
console.log(JSON.stringify(res, null, 0).slice(0, 2500));
await browser.close();
