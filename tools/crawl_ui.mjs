import { createRequire } from "node:module";
import fs from "node:fs";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(4000);
const collect = async () => page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (!t || t.length < 2) continue;
    if (/[\u4e00-\u9fff]/.test(t)) continue;
    if (!/[A-Za-z]{2,}/.test(t)) continue;
    out.add(t);
  }
  document.querySelectorAll("[title],[placeholder],[aria-label]").forEach(el => {
    ["title", "placeholder", "aria-label"].forEach(a => {
      const v = el.getAttribute(a);
      if (v && v.trim().length > 1 && !/[\u4e00-\u9fff]/.test(v) && /[A-Za-z]{2,}/.test(v)) out.add(v.trim());
    });
  });
  return [...out];
});
const all = new Set();
const add = arr => arr.forEach(x => all.add(x));
await page.getByRole("button", { name: "设置" }).first().click();
await page.waitForTimeout(1200);
add(await collect());
for (const tab of ["Interface", "Notifications", "System", "Legacy UI", "Display"]) {
  const btn = page.getByRole("button", { name: tab, exact: true }).first();
  if (await btn.count()) { await btn.click(); await page.waitForTimeout(900); add(await collect()); }
}
await page.getByRole("button", { name: "返回" }).first().click().catch(() => {});
await page.waitForTimeout(800);
add(await collect());
const list = [...all].sort((a, b) => a.length - b.length);
fs.writeFileSync("D:/自制产物/Gravend 汉化/data/ui_english.json", JSON.stringify(list, null, 0), "utf-8");
console.log("COUNT", list.length);
console.log("SAMPLE", JSON.stringify(list.slice(0, 40)));
await browser.close();
