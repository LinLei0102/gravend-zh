import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const page = await (await browser.newContext()).newPage();
await page.goto("http://127.0.0.1:8902/", { waitUntil: "load" });
await page.waitForTimeout(2500);
const s = "When you level up, you gain 属性 based on your current 职业. By donating all your 经验, you can level up again as a different 职业, potentially with better 属性成长. Your 等级上限 stays the same.";
const res = await page.evaluate((x) => {
  const out = window.__zhTranslate(x);
  return { out, terms: ["属性","职业","经验","属性成长","等级上限"].map(t => [t, out ? out.indexOf(t) : -2]) };
}, s);
console.log(JSON.stringify(res).slice(0, 600));
await browser.close();
