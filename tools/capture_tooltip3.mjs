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
  await page.waitForTimeout(1000);
  const ok = await page.evaluate(() => [...document.querySelectorAll("button")].some(b => b.innerText.trim() === "角色"));
  if (ok) break;
  await page.evaluate(() => { const b = document.querySelector("button"); if (b) b.click(); });
}
// 关弹窗 + 点角色
for (let i = 0; i < 6; i++) {
  await page.keyboard.press("Escape");
  await page.evaluate(() => {
    const x = [...document.querySelectorAll("button")].find(b => b.innerText.trim() === "✕" || b.getAttribute("aria-label") === "Close");
    if (x) x.click();
  });
  await page.waitForTimeout(400);
}
await page.evaluate(() => { const t = [...document.querySelectorAll("button")].find(b => b.innerText.trim() === "角色"); if (t) t.click(); });
await page.waitForTimeout(2000);
const has = await page.evaluate(() => document.body.innerText.includes("力量") && document.body.innerText.includes("防御"));
console.log("CHAR_OPEN", has);
await page.evaluate(() => {
  window.__cap = []; window.__seen = new WeakSet();
  const snap = el => {
    if (!el || el.nodeType !== 1 || window.__seen.has(el)) return;
    window.__seen.add(el);
    const t = (el.textContent || "").trim();
    if (!t || !/[A-Za-z]{3,}/.test(t) || t.length < 8) return;
    window.__cap.push({ tag: el.tagName, cls: (typeof el.className === "string" ? el.className : "").slice(0, 160), html: el.outerHTML.slice(0, 700), text: t.slice(0, 200) });
  };
  new MutationObserver(muts => muts.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1) { snap(n); n.querySelectorAll && n.querySelectorAll("*").forEach(snap); } })))
    .observe(document.documentElement, { childList: true, subtree: true });
});
const card = page.locator("button[data-state]", { hasText: "防御" }).first();
console.log("DEF_CARD", await card.count());
if (await card.count()) {
  const b = await card.boundingBox();
  if (b) { await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.waitForTimeout(2500); }
}
const cap = await page.evaluate(() => window.__cap.slice(0, 5));
console.log("CAP", JSON.stringify(cap).slice(0, 2200));
await browser.close();
