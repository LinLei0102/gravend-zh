import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(5000);
for (let i = 0; i < 9; i++) {
  const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean));
  if (!btns.length) break;
  const t = btns.find(x => /携此自我前行|继续|开始|确定|确认|进入|关闭/.test(x)) || btns[0];
  try { await page.getByRole("button", { name: t }).first().click({ timeout: 1500 }); } catch { break; }
  await page.waitForTimeout(1800);
}
await page.waitForTimeout(2500);
const collect = async () => page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (!t || t.length < 2 || /[\u4e00-\u9fff]/.test(t) || !/[A-Za-z]{2,}/.test(t)) continue;
    out.add(t);
  }
  document.querySelectorAll("[title],[aria-label]").forEach(el => ["title","aria-label"].forEach(a => {
    const v = el.getAttribute(a);
    if (v && v.trim().length > 1 && !/[\u4e00-\u9fff]/.test(v) && /[A-Za-z]{2,}/.test(v)) out.add(v.trim());
  }));
  return [...out];
});
const a = await collect();
console.log("INGAME_LEFT", a.length, JSON.stringify(a.slice(0, 40)));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/ingame-zh2.png" });
await browser.close();
