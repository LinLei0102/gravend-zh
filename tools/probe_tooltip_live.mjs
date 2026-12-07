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
await page.waitForTimeout(4000);
await page.getByRole("button", { name: /携此自我前行/ }).first().click().catch(() => {});
await page.waitForTimeout(5000);
// 打开角色面板
const tab = page.getByRole("button", { name: "角色", exact: true }).first();
console.log("TAB_COUNT", await tab.count());
if (await tab.count()) { await tab.click().catch(() => {}); await page.waitForTimeout(1500); }
const cards = await page.evaluate(() => [...document.querySelectorAll("button[data-state]")].map(b => b.innerText.trim()).slice(0, 12));
console.log("CARDS", JSON.stringify(cards));
const def = page.locator("button[data-state]", { hasText: "防御" }).first();
if (await def.count()) {
  await def.hover();
  await page.waitForTimeout(1200);
  const tip = await page.evaluate(() => {
    const t = [...document.querySelectorAll("[data-radix-popper-content-wrapper], [role=tooltip], [data-state=delayed-open]")];
    return t.map(e => e.innerText.slice(0, 200));
  });
  console.log("TOOLTIP", JSON.stringify(tip).slice(0, 600));
  const html = await page.evaluate(() => {
    const t = document.querySelector("[data-radix-popper-content-wrapper]");
    return t ? t.innerHTML.slice(0, 700) : "NONE";
  });
  console.log("HTML", html);
}
await browser.close();
