import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push(String(e.message).slice(0, 160)));
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
await page.getByRole("button", { name: "设置" }).first().click();
await page.waitForTimeout(1200);
for (const tab of ["界面", "通知", "系统", "旧版界面", "显示"]) {
  await page.getByRole("button", { name: tab, exact: true }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1200);
  const t = await page.evaluate(() => document.body.innerText);
  const eng = await page.evaluate(() => {
    const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const v = w.currentNode.nodeValue.trim(); if (v && /[A-Za-z]{3,}/.test(v) && !/[\u4e00-\u9fff]/.test(v)) out.push(v.slice(0, 40)); }
    return [...new Set(out)].slice(0, 8);
  });
  console.log("TAB", tab, "len", t.length, "eng", JSON.stringify(eng));
}
await page.getByRole("button", { name: "界面", exact: true }).first().click();
await page.waitForTimeout(1000);
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/settings-interface-zh.png" });
console.log("BODY", JSON.stringify((await page.evaluate(() => document.body.innerText)).slice(0, 700)));
console.log("STATS", JSON.stringify(await page.evaluate(() => window.__zhPatchStats)));
console.log("ERR", JSON.stringify(errs.slice(0, 4)));
await browser.close();
