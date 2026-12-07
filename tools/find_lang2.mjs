import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
const page = await ctx.newPage();
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(4500);
await page.getByRole("button", { name: "Settings" }).first().click();
await page.waitForTimeout(1500);
const info = await page.evaluate(() => {
  const btns = [...document.querySelectorAll("button")].map(b => ({ t: (b.innerText || "").trim().slice(0, 50), title: b.getAttribute("title") || "" })).filter(b => b.t || b.title);
  return { panelText: document.body.innerText.slice(0, 900), btns };
});
console.log("PANEL", JSON.stringify(info.panelText));
console.log("BTNS", JSON.stringify(info.btns).slice(0, 1200));
await page.screenshot({ path: "D:/自制产物/Gravend 汉化/shots/settings-panel.png" });
await browser.close();
