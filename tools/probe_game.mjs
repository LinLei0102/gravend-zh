import { createRequire } from "node:module";
import fs from "node:fs";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const OUT = "D:/自制产物/Gravend 汉化/shots";
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push(String(e.message).slice(0, 160)));
await page.addInitScript(() => window.localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8899/", { waitUntil: "load" });
await page.waitForTimeout(5000);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(6000);
await page.screenshot({ path: OUT + "/zh-game0.png" });
console.log("AFTER_START", JSON.stringify((await page.evaluate(() => document.body.innerText)).slice(0, 800)));
// try clicking through any dialogs
for (let i = 0; i < 6; i++) {
  const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean));
  console.log("STEP" + i, JSON.stringify(btns.slice(0, 12)));
  if (!btns.length) break;
  const target = btns.find(t => /继续|开始|确定|好的|确认|进入|离开|关闭|Okay|Continue|Start/.test(t)) || btns[0];
  try { await page.getByRole("button", { name: target }).first().click({ timeout: 2000 }); } catch (e) { break; }
  await page.waitForTimeout(2500);
}
await page.screenshot({ path: OUT + "/zh-game1.png" });
const text = await page.evaluate(() => document.body.innerText);
console.log("TEXT_LEN", text.length);
console.log("TEXT", JSON.stringify(text.slice(0, 3000)));
// detect english words in dom
const eng = await page.evaluate(() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const t = w.currentNode.nodeValue.trim();
    if (t && /[A-Za-z]{3,}/.test(t) && !/[\u4e00-\u9fff]/.test(t)) out.push(t.slice(0, 90));
  }
  return [...new Set(out)].slice(0, 60);
});
console.log("ENGLISH_NODES", JSON.stringify(eng));
console.log("ERRORS", JSON.stringify(errs.slice(0, 5)));
await browser.close();
