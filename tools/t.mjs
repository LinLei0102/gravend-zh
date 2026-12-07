import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const o = await pg.evaluate(() => ["Apply changes","Net:","Allow Flesh Merchant Golems to spend gold to buy Blank Golems"].map(t => [t, window.__zhTranslate(t)]));
console.log(JSON.stringify(o)); await b.close();
