import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push(String(e.message).slice(0, 200)));
await page.addInitScript(() => { localStorage.setItem("gravend.locale", "zh-Hans"); localStorage.setItem("gravend.tutorialDone", "true"); });
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(5000);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(6000);
for (let i = 0; i < 8; i++) {
  const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean));
  if (!btns.length) break;
  const t = btns.find(x => /继续|开始|确定|好的|确认|进入|离开|关闭|携此自我前行|Okay|Continue|Start/i.test(x)) || btns[0];
  try { await page.getByRole("button", { name: t }).first().click({ timeout: 1500 }); } catch { break; }
  await page.waitForTimeout(2000);
}
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/dist-zh-ingame.png" });
const txt = await page.evaluate(() => document.body.innerText);
console.log("TEXT", JSON.stringify(txt.slice(0, 700)));
const eng = await page.evaluate(() => {
  const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const t = w.currentNode.nodeValue.trim(); if (t && /[A-Za-z]{3,}/.test(t) && !/[\u4e00-\u9fff]/.test(t)) out.push(t.slice(0, 80)); }
  return [...new Set(out)].slice(0, 40);
});
console.log("ENGLISH", JSON.stringify(eng));
console.log("ERRORS", JSON.stringify(errs.slice(0, 5)));
await browser.close();
