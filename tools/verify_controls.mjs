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
await page.waitForTimeout(4000);
const collect = async () => page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (!t || t.length < 2 || /[\u4e00-\u9fff]/.test(t) || !/[A-Za-z]{2,}/.test(t)) continue;
    out.add(t);
  }
  return [...out];
});
await page.getByRole("button", { name: "操作" }).first().click().catch(() => {});
await page.waitForTimeout(1800);
const left = await collect();
console.log("CONTROLS_LEFT", left.length, JSON.stringify(left.slice(0, 25)));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/controls-zh2.png" });
await page.getByRole("button", { name: /返回/ }).first().click().catch(() => {});
await page.waitForTimeout(700);
await page.getByRole("button", { name: "设置" }).first().click().catch(() => {});
await page.waitForTimeout(1500);
const left2 = await collect();
console.log("SETTINGS_LEFT", left2.length, JSON.stringify(left2.slice(0, 20)));
console.log("STATS", JSON.stringify(await page.evaluate(() => window.__zhPatchStats)));
console.log("ERR", JSON.stringify(errs.slice(0, 3)));
await browser.close();
