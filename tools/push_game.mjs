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
  const hasTabs = await page.evaluate(() => [...document.querySelectorAll("button")].some(b => b.innerText.trim() === "角色"));
  if (hasTabs) { console.log("TABS_AT", i); break; }
  await page.evaluate(() => {
    const b = document.querySelector("button");
    if (b) b.click();
  });
}
const tabs = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean).slice(0, 15));
console.log("BTNS", JSON.stringify(tabs));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/ingame-state2.png" });
await browser.close();
