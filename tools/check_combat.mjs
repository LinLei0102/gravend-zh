import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push(String(e.message).slice(0, 140)));
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(4000);
await page.getByRole("button", { name: /携此自我前行/ }).first().click().catch(() => {});
await page.waitForTimeout(6000);
const txt = await page.evaluate(() => document.body.innerText);
console.log("LEN", txt.length);
const eng = await page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const v = w.currentNode.nodeValue.trim(); if (v && /[A-Za-z]{2,}/.test(v) && !/[\u4e00-\u9fff]/.test(v)) out.add(v.slice(0, 50)); }
  return [...out];
});
console.log("ENGLISH", eng.length, JSON.stringify(eng.slice(0, 25)));
console.log("SNIPPET", JSON.stringify(txt.slice(0, 400)));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/combat-zh-after.png" });
console.log("ERR", JSON.stringify(errs.slice(0, 3)));
await browser.close();
