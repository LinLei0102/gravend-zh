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
// 关掉可能的引导浮层
await page.evaluate(() => {
  const kill = [...document.querySelectorAll("button")].find(b => b.innerText.trim() === "✕" || b.innerText.includes("立即装备") || b.innerText.includes("拿起木棍"));
  if (kill) kill.click();
});
await page.waitForTimeout(800);
await page.evaluate(() => {
  const tab = [...document.querySelectorAll("button")].find(b => b.innerText.trim() === "角色");
  if (tab) tab.click();
});
await page.waitForTimeout(1500);
await page.evaluate(() => {
  window.__cap = []; window.__seen = new WeakSet();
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
const cards = await page.evaluate(() => [...document.querySelectorAll("button[data-state]")].map(b => b.innerText.trim()).slice(0, 12));
console.log("CARDS", JSON.stringify(cards));
const def = page.locator("button[data-state]", { hasText: "防御" }).first();
if (await def.count()) {
  const box = await def.boundingBox();
  if (box) { await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2); await page.waitForTimeout(2500); }
}
const cap = await page.evaluate(() => window.__cap.slice(0, 6));
console.log("CAPTURED", cap.length);
console.log(JSON.stringify(cap).slice(0, 2200));
await browser.close();
