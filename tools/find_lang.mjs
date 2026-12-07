import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(5000);
const info = await page.evaluate(() => {
  const btns = [...document.querySelectorAll("button,[role=button],a")].map(b => {
    const r = b.getBoundingClientRect();
    return { text: (b.innerText || "").trim().slice(0, 40), title: b.getAttribute("title") || "", aria: b.getAttribute("aria-label") || "", x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) };
  }).filter(b => b.text || b.title || b.aria);
  const langHits = btns.filter(b => /language|语言|lang/i.test(b.text + b.title + b.aria));
  return { total: btns.length, langHits, sample: btns.slice(0, 18), loc: localStorage.getItem("gravend.locale") };
});
console.log(JSON.stringify(info, null, 1).slice(0, 2500));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/fresh-intro.png" });
await browser.close();
