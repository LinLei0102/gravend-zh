import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const o = await pg.evaluate(() => ["物品: Golem","物品: Blank Xyz","任务: Blank Golem","x: Blank Golem"].map(x => [x, window.__zhTranslate(x)]));
console.log(JSON.stringify(o).slice(0, 700)); await b.close();
