import { createRequire } from "node:module";
const require = createRequire("file:///C:/Users/Administrator/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/");
const { chromium } = require("playwright");
const b = await chromium.launch(); const pg = await (await b.newContext()).newPage();
await pg.goto("http://127.0.0.1:8902/", { waitUntil: "load" }); await pg.waitForTimeout(2500);
const res = await pg.evaluate(async () => {
  const host = document.createElement("div");
  let html = "";
  for (let i = 0; i < 1500; i++) html += '<div class="r"><span>Watchtower</span><span class="tabular-nums">' + i + '</span><span> 0% - 5s left</span></div>';
  host.innerHTML = html; document.body.appendChild(host);
  await new Promise(r => setTimeout(r, 2500));
  const t0 = performance.now();
  // 触发一次扫描
  host.appendChild(document.createElement("span"));
  await new Promise(r => setTimeout(r, 1200));
  return { sweepMs: window.__zhSweepMs || null, sample: host.querySelector(".r").textContent.slice(0, 40) };
});
console.log(JSON.stringify(res)); await b.close();
