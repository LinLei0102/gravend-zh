import { createRequire } from "node:module";
import fs from "node:fs";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(3500);
await page.getByRole("button", { name: "新游戏" }).first().click();
await page.waitForTimeout(4500);
for (let i = 0; i < 9; i++) {
  const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => b.innerText.trim()).filter(Boolean));
  if (!btns.length) break;
  const t = btns.find(x => /携此自我前行|开始|确定|确认|进入|下一步|继续/.test(x)) || btns[0];
  try { await page.getByRole("button", { name: t }).first().click({ timeout: 1500 }); } catch { break; }
  await page.waitForTimeout(1500);
}
await page.waitForTimeout(1500);
const collect = async () => page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (!t || t.length < 2 || /[\u4e00-\u9fff]/.test(t) || !/[A-Za-z]{2,}/.test(t)) continue;
    out.add(t);
  }
  document.querySelectorAll("[title],[aria-label],[placeholder]").forEach(el => ["title","aria-label","placeholder"].forEach(a => {
    const v = el.getAttribute(a);
    if (v && v.trim().length > 1 && !/[\u4e00-\u9fff]/.test(v) && /[A-Za-z]{2,}/.test(v)) out.add(v.trim());
  }));
  return [...out];
});
const all = new Set();
(await collect()).forEach(x => all.add(x));
for (const tab of ["角色", "物品", "技能", "装备", "设置"]) {
  const b = page.getByRole("button", { name: tab, exact: true }).first();
  if (await b.count()) {
    await b.click({ timeout: 5000 }).catch(() => {});
    await page.waitForTimeout(1500);
    (await collect()).forEach(x => all.add(x));
    await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/ingame-" + tab + ".png" });
  }
}
const list = [...all].sort();
fs.writeFileSync("D:/自制产物/Gravend 汉化/data/ui_ingame_en.json", JSON.stringify(list, null, 0), "utf-8");
console.log("COUNT", list.length);
console.log(JSON.stringify(list.slice(0, 70)));
await browser.close();
