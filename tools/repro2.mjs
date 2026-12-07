import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1400, height: 900 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push("PAGEERROR " + String(e.message).slice(0, 200)));
page.on("console", m => { if (m.type() === "error") errs.push("CONSOLE " + m.text().slice(0, 200)); });
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3000);
await page.getByRole("button", { name: "设置" }).first().click();
await page.waitForTimeout(1000);
const t0 = Date.now();
await page.evaluate(() => {
  const b = [...document.querySelectorAll("button")].find(x => x.textContent.trim() === "界面");
  b.click();
});
console.log("CLICK_MS", Date.now() - t0);
await page.waitForTimeout(2000);
const alive = await Promise.race([
  page.evaluate(() => document.body.innerText.length).then(v => "ALIVE " + v),
  new Promise(r => setTimeout(() => r("HUNG"), 5000)),
]);
console.log("STATE", alive);
console.log("ERRORS", JSON.stringify(errs.slice(0, 5)));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/bug2.png", timeout: 8000 }).catch(e => console.log("SHOT_FAIL", e.message.slice(0, 80)));
await browser.close();
