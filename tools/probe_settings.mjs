import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(4000);
await page.getByRole("button", { name: "Settings" }).first().click();
await page.waitForTimeout(1500);
const info = await page.evaluate(() => {
  const tabs = [...document.querySelectorAll("button")].filter(b => /^(Display|Interface|Notifications|System|Legacy UI)$/.test(b.innerText.trim()));
  const first = tabs[0];
  const bar = first ? first.parentElement : null;
  const back = [...document.querySelectorAll("button")].find(b => /Back/.test(b.innerText));
  const modal = document.querySelector('[role="dialog"]') || (bar ? bar.closest("div[class*='fixed'], div[class*='absolute']") : null);
  return {
    tabs: tabs.map(t => t.innerText.trim()),
    barClass: bar ? bar.className : null,
    barHTML: bar ? bar.outerHTML.slice(0, 700) : null,
    backHTML: back ? back.outerHTML.slice(0, 300) : null,
    backParentClass: back ? back.parentElement.className : null,
    dialogCount: document.querySelectorAll('[role="dialog"]').length
  };
});
console.log(JSON.stringify(info, null, 1).slice(0, 2500));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/settings-full.png" });
await browser.close();
