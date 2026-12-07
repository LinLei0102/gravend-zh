import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
await page.getByRole("button", { name: "设置" }).first().click();
await page.waitForTimeout(1000);
for (const tab of ["系统", "界面", "通知", "旧版界面", "显示"]) {
  const b = page.getByRole("button", { name: tab, exact: true }).first();
  if (await b.count()) { await b.click(); await page.waitForTimeout(700); }
}
await page.getByRole("button", { name: "系统", exact: true }).first().click();
await page.waitForTimeout(800);
const t = await page.evaluate(() => document.body.innerText);
const i = t.indexOf("共享设置");
console.log("SECTION", JSON.stringify(i >= 0 ? t.slice(i, i + 420) : t.slice(0, 300)));
const eng = await page.evaluate(() => {
  const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const v = w.currentNode.nodeValue.trim(); if (v && /[A-Za-z]{3,}/.test(v) && !/[\u4e00-\u9fff]/.test(v)) out.push(v.slice(0, 40)); }
  return [...new Set(out)];
});
console.log("ENGLISH_LEFT", JSON.stringify(eng));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/settings-system-zh.png" });
await browser.close();
