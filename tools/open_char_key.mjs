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
// 找标签元素
const tabInfo = await page.evaluate(() => [...document.querySelectorAll("*")].filter(e => e.children.length === 0 && e.textContent.trim() === "角色").map(e => ({ tag: e.tagName, cls: e.className, parent: e.parentElement && e.parentElement.tagName })).slice(0, 4));
console.log("TAB", JSON.stringify(tabInfo));
// 键盘方式
for (const k of ["c", "C"]) { await page.keyboard.press(k); await page.waitForTimeout(1200); }
const after = await page.evaluate(() => ({
  statCards: [...document.querySelectorAll("button[data-state]")].map(b => b.innerText.trim()).slice(0, 12),
  text: document.body.innerText.slice(0, 120)
}));
console.log("AFTER_KEY", JSON.stringify(after).slice(0, 600));
await browser.close();
