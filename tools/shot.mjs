import { createRequire } from "node:module";
import fs from "node:fs";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");

const OUT = "D:/自制产物/Gravend 汉化/shots";
fs.mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });

async function run(locale, tag) {
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(String(e.message).slice(0, 200)));
  page.on("console", m => { if (m.type() === "error") errors.push("console:" + m.text().slice(0, 160)); });
  await page.addInitScript(l => { window.localStorage.setItem("gravend.locale", l); }, locale);
  await page.goto("http://127.0.0.1:8899/", { waitUntil: "load", timeout: 60000 });
  await page.waitForTimeout(7000);
  await page.screenshot({ path: OUT + "/" + tag + "-intro.png" });
  console.log("=== " + tag + " ===");
  console.log("ERRORS", JSON.stringify(errors.slice(0, 6)));
  console.log("TEXT", JSON.stringify((await page.evaluate(() => document.body.innerText)).slice(0, 900)));
  const buttons = await page.evaluate(() => [...document.querySelectorAll("button")].map(b => (b.innerText || b.getAttribute("aria-label") || "").trim()).filter(Boolean).slice(0, 25));
  console.log("BUTTONS", JSON.stringify(buttons));
  await page.close();
}
await run("en", "en");
await run("zh-Hans", "zh");
await browser.close();
