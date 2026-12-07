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
    if (!t || t.length < 2 || /[\u4e00-\u9fff]/.test(t) || !/[A-Za-z]{2,}/.test(t)) continue;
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
const add = a => a.forEach(x => all.add(x));
// Controls 面板
await page.getByRole("button", { name: "操作" }).first().click().catch(() => {});
await page.waitForTimeout(1500);
add(await collect());
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/controls-zh.png" });
await page.getByRole("button", { name: /返回|Back/ }).first().click().catch(() => {});
await page.waitForTimeout(800);
// 进游戏
await page.getByRole("button", { name: "新游戏" }).first().click().catch(() => {});
await page.waitForTimeout(5000);
for (let i = 0; i < 8; i++) {
  const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean));
  if (!btns.length) break;
  const t = btns.find(x => /携此自我前行|继续|开始|确定|确认|进入|关闭/.test(x)) || btns[0];
  try { await page.getByRole("button", { name: t }).first().click({ timeout: 1500 }); } catch { break; }
  await page.waitForTimeout(1800);
}
await page.waitForTimeout(2500);
add(await collect());
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/ingame-zh-hud.png" });
const list = [...all].sort();
fs.writeFileSync("D:/自制产物/Gravend 汉化/data/ui_english2.json", JSON.stringify(list, null, 0), "utf-8");
console.log("COUNT", list.length);
console.log(JSON.stringify(list.slice(0, 60)));
await browser.close();
