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
for (let i = 0; i < 20; i++) {
  await page.waitForTimeout(1500);
  const state = await page.evaluate(() => ({
    tabs: [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(t => ["角色","物品","技能","装备","设置"].includes(t)),
    texts: document.body.innerText.slice(0, 60),
  }));
  if (state.tabs.length) { console.log("TABS_FOUND", JSON.stringify(state.tabs)); break; }
  // 尝试推进对话/战斗
  const ok = await page.getByRole("button", { name: /继续|确定|关闭|离开|下一步/ }).first().click({ timeout: 800 }).then(() => true).catch(() => false);
  if (i % 5 === 0) console.log("i", i, "text", JSON.stringify(state.texts));
}
const tabs = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean).slice(0, 20));
console.log("BTNS", JSON.stringify(tabs));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/ingame-state.png" });
await browser.close();
