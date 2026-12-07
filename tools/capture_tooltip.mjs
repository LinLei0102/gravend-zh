import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3000);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(3500);
await page.getByRole("button", { name: /携此自我前行/ }).first().click().catch(() => {});
for (let i = 0; i < 25; i++) {
  await page.waitForTimeout(1200);
  const ok = await page.evaluate(() => [...document.querySelectorAll("button")].some(b => b.innerText.trim() === "角色"));
  if (ok) break;
  await page.evaluate(() => { const b = document.querySelector("button"); if (b) b.click(); });
}
await page.getByRole("button", { name: "角色", exact: true }).first().click().catch(e => console.log("CHAR_FAIL", e.message.slice(0, 60)));
await page.waitForTimeout(1500);
// 开始抓取
await page.evaluate(() => {
  window.__cap = [];
  window.__seen = new WeakSet();
  const snap = el => {
    if (!el || el.nodeType !== 1 || window.__seen.has(el)) return;
    window.__seen.add(el);
    const t = (el.textContent || "").trim();
    if (!t || !/[A-Za-z]{3,}/.test(t) || t.length < 8) return;
    window.__cap.push({ tag: el.tagName, cls: (typeof el.className === "string" ? el.className : "").slice(0, 200), html: el.outerHTML.slice(0, 600), text: t.slice(0, 240) });
  };
  new MutationObserver(muts => muts.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1) { snap(n); n.querySelectorAll && n.querySelectorAll("*").forEach(snap); } })))
    .observe(document.documentElement, { childList: true, subtree: true });
});
const def = page.locator("button[data-state]", { hasText: "防御" }).first();
console.log("DEF_CARD", await def.count());
if (await def.count()) {
  await def.hover();
  await page.waitForTimeout(2500);
  await page.mouse.move(5, 5);
  await page.waitForTimeout(500);
}
const cap = await page.evaluate(() => window.__cap.slice(-8));
console.log("CAPTURED", cap.length);
console.log(JSON.stringify(cap).slice(0, 2000));
await browser.close();
