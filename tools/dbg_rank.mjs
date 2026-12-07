import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const s = "Rank = purchased → planned. Price = the next rank cost, or a full refund when decreasing ranks. Rank decreases refund Prestige at full price; no refund fee.";
const o = await pg.evaluate((x) => ({ why: window.__zhWhy(x), has: window.__zhHas(x) }), s);
console.log(JSON.stringify(o).slice(0, 600)); await b.close();
