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
const collect = async () => page.evaluate(() => {
  const out = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || "").trim();
    if (!t || t.length < 2 || /[\u4e00-\u9fff]/.test(t) || !/[A-Za-z]{2,}/.test(t)) continue;
    out.add(t);
  }
  document.querySelectorAll("[title],[placeholder],[aria-label]").forEach(el => ["title","placeholder","aria-label"].forEach(a => {
    const v = el.getAttribute(a);
    if (v && v.trim().length > 1 && !/[\u4e00-\u9fff]/.test(v) && /[A-Za-z]{2,}/.test(v)) out.add(v.trim());
  }));
  return [...out];
});
const all = new Set(); const add = a => a.forEach(x => all.add(x));
await page.getByRole("button", { name: "设置" }).first().click();
await page.waitForTimeout(1200);
for (const tab of ["系统", "界面", "通知", "旧版界面", "显示"]) {
  const b = page.getByRole("button", { name: tab, exact: true }).first();
  if (await b.count()) { await b.click(); await page.waitForTimeout(900); add(await collect()); }
}
// 找共享设置里的按钮（可能叫 Use Slot 1's settings）
const slotBtn = page.locator("button", { hasText: /Use Slot|Use the vanity/i }).first();
if (await slotBtn.count()) {
  await slotBtn.click();
  await page.waitForTimeout(1200);
  add(await collect());
  await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/shared-settings-dialog.png" });
}
const list = [...all].sort();
fs.writeFileSync("D:/自制产物/Gravend 汉化/data/ui_english3.json", JSON.stringify(list, null, 0), "utf-8");
console.log("COUNT", list.length);
console.log(JSON.stringify(list));
await browser.close();
