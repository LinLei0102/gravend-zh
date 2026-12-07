import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const o = await pg.evaluate(() => ({
  why: window.__zhWhy("物品: Blank Golem"),
  blank: window.__zhTranslate("Blank Golem"),
  item: window.__zhTranslate("物品: Blank")
}));
console.log(JSON.stringify(o).slice(0, 600)); await b.close();
