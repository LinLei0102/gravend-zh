import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const page = await (await browser.newContext()).newPage();
await page.goto("http://127.0.0.1:8902/", { waitUntil: "load" });
await page.waitForTimeout(2500);
const res = await page.evaluate(() => ({
  temple: window.__zhTranslate("Upgrading this temple by 正在修复祭坛 makes each 祭坛使你神殿的力量翻倍 (boosting your prestige multiplier)."),
  need: window.__zhTranslate("(need 2.0k more)"),
  need2: window.__zhTranslate("(need 200 more)")
}));
console.log(JSON.stringify(res).slice(0, 600));
await browser.close();
