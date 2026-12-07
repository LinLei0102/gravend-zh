import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const o = await pg.evaluate(() => {
  const before = JSON.stringify(window.__zhPatchStats || {});
  const r1 = window.__zhTranslate("物品: Golem");
  const mid = JSON.stringify(window.__zhPatchStats || {});
  const r2 = window.__zhTranslate("物品: Zzz");
  const after = JSON.stringify(window.__zhPatchStats || {});
  return { r1, r2, before, mid, after };
});
console.log(JSON.stringify(o).slice(0, 700)); await b.close();
