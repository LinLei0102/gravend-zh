# -*- coding: utf-8 -*-
import io, re
BASE = r"D:/自制产物/Gravend 汉化"
tp = BASE + "/tools/dom_patch_template.js"
s = io.open(tp, encoding="utf-8").read()
# boot 延迟到 DOM 就绪
old = """  function boot() {
    try { bootInner(); } catch (e) { try { console.error("[zh-patch] BOOT ERROR", e && e.message); } catch (e2) {} }
  }"""
new = """  function boot() {
    if (!document.body) {
      document.addEventListener("DOMContentLoaded", boot, { once: true });
      return;
    }
    try { bootInner(); } catch (e) { try { console.error("[zh-patch] BOOT ERROR", e && e.message); } catch (e2) {} }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { try { boot(); } catch (e) {} }, { once: true });
  else setTimeout(function () { try { boot(); } catch (e) {} }, 0);"""
assert old in s
s = s.replace(old, new, 1)
# 立刻安装 attachShadow 钩子（在 boot 前已在 IIFE 顶部执行）
io.open(tp, "w", encoding="utf-8").write(s)

# 把三个补丁脚本移到 <head> 最前
idx = BASE + "/dist/index.html"
h = io.open(idx, encoding="utf-8").read()
tags = re.findall(r'<script[^>]*src="[^"]*zh-[^"]*"[^>]*></script>', h)
for t in tags:
    h = h.replace(t, "")
block = "".join(tags)
h = re.sub(r"(<head[^>]*>)", r"\1\n" + block.replace("\\", "\\\\"), h, count=1)
io.open(idx, "w", encoding="utf-8").write(h)
print("MOVED", len(tags), "TAGS")
print([x[:80] for x in tags])
