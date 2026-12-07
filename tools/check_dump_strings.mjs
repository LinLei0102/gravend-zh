import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 800, height: 600 } });
const page = await ctx.newPage();
await page.addInitScript(() => localStorage.setItem("gravend.locale", "zh-Hans"));
await page.goto("http://127.0.0.1:8900/", { waitUntil: "load" });
await page.waitForTimeout(2500);
const res = await page.evaluate(() => {
  const tests = ["Splinter Defense", "Cooldown: 200 ticks.", "Granted by gear.", "Applies Armor Break (6s).",
    "Ignores enemy DEF.", "Estimated damage: 10",
    "20-second cooldown. Deal 10 flat damage, ignoring enemy DEF, and apply Armor Break to the enemy for 6 seconds, reducing their DEF by 100%. Usable only in combat."];
  return tests.map(t => [t.slice(0, 40), window.__zhTranslate(t)]);
});
console.log(JSON.stringify(res, null, 0).slice(0, 1200));
await browser.close();
