import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const url = process.argv[2] || "http://127.0.0.1:8899/";
const locale = process.argv[3] || "en";
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1400, height: 900 } });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", e => errs.push("PAGEERROR " + String(e.message).slice(0, 200)));
await page.addInitScript(l => localStorage.setItem("gravend.locale", l), locale);
await page.goto(url, { waitUntil: "load", timeout: 30000 });
await page.waitForTimeout(3000);
const openSettings = locale === "zh-Hans" ? "设置" : "Settings";
await page.getByRole("button", { name: openSettings }).first().click();
await page.waitForTimeout(1000);
const tabName = locale === "zh-Hans" ? "界面" : "Interface";
const t0 = Date.now();
await page.evaluate(n => {
  const b = [...document.querySelectorAll("button")].find(x => x.textContent.trim() === n);
  if (b) b.click();
}, tabName).catch(e => console.log("EVAL_FAIL", e.message.slice(0, 60)));
console.log("EVAL_MS", Date.now() - t0);
const state = await Promise.race([
  page.evaluate(() => document.body.innerText.length),
  new Promise(r => setTimeout(() => r("HUNG"), 6000)),
]);
console.log("STATE", state);
console.log("ERRORS", JSON.stringify(errs.slice(0, 4)));
process.exit(0);
