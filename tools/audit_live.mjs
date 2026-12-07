import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1400, height: 900 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
const res = await page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (t.length < 4) continue;
    if (!/[A-Za-z]{3,}/.test(t)) continue;
    if (/^[\d\s.,%+\-–—/×x]+$/.test(t)) continue;
    out.add(t.slice(0, 90));
  }
  return [...out].slice(0, 40);
});
console.log("REMAINING", res.length);
console.log(JSON.stringify(res, null, 0).slice(0, 2000));
await browser.close();
