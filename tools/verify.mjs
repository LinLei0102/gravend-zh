import { createRequire } from "node:module";
import fs from "node:fs";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const OUT = "D:/自制产物/Gravend 汉化/shots";
const PORT = process.env.PORT || "8900";
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
async function run(locale, tag) {
  const page = await ctx.newPage();
  const errs = [];
  page.on("pageerror", e => errs.push(String(e.message).slice(0, 200)));
  await page.addInitScript(l => window.localStorage.setItem("gravend.locale", l), locale);
  await page.goto("http://127.0.0.1:" + PORT + "/", { waitUntil: "load", timeout: 60000 });
  await page.waitForTimeout(6000);
  await page.screenshot({ path: OUT + "/dist-" + tag + "-intro.png" });
  const intro = await page.evaluate(() => document.body.innerText);
  console.log(tag + "_INTRO", JSON.stringify(intro.slice(0, 400)));
  console.log(tag + "_ERRORS", JSON.stringify(errs.slice(0, 4)));
  await page.close();
  return intro;
}
await run("zh-Hans", "zh");
await run("en", "en");
await browser.close();
