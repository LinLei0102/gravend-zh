import fs from "node:fs";
const src = fs.readFileSync("D:/自制产物/Gravend 汉化/dist/assets/index-dyHaWIeK.js", "utf8");
try { new Function(src); console.log("PARSE_OK"); }
catch (e) {
  const m = String(e.stack || "").split("\n").slice(0, 4);
  const idx = Number((String(e.message).match(/position (\d+)/) || [])[1] || -1);
  console.log(JSON.stringify({ msg: e.message.slice(0, 120), lines: m, ctx: idx > 0 ? src.slice(Math.max(0, idx - 200), idx + 120) : null }));
}
