# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
# 1) 容器扫描用 childElementCount 代替 querySelectorAll("*")
s = s.replace('if (el.querySelectorAll("*").length > 10) return;  // 只处理单行级元素',
              'if ((el.childElementCount || 0) > 10) return;  // 只处理单行级元素（低成本判据）')
# 2) 扫描间隔自适应：慢时退避
s = s.replace("""    if (!sweepTimer) sweepTimer = setInterval(function () {
      var t0 = (window.performance && performance.now) ? performance.now() : Date.now();
      try { sweep(); } catch (e) {}
      var dt = ((window.performance && performance.now) ? performance.now() : Date.now()) - t0;
      if (dt > 120) sweepSkip = 1;           // 太慢就跳过一个周期，避免卡顿
      else if (sweepSkip) sweepSkip--;
    }, 500);""",
"""    if (!sweepTimer) sweepTimer = setInterval(function () {
      var t0 = (window.performance && performance.now) ? performance.now() : Date.now();
      try { sweep(); } catch (e) {}
      var dt = ((window.performance && performance.now) ? performance.now() : Date.now()) - t0;
      window.__zhSweepMs = dt;
      if (dt > 60) { sweepBackoff = Math.min(6, sweepBackoff + 1); }        // 慢 → 逐步退避
      else if (dt < 20 && sweepBackoff > 0) { sweepBackoff--; }
      if (sweepBackoff) { sweepSkip = sweepBackoff; }
    }, 600);""")
s = s.replace("  var sweepSkip = 0;", "  var sweepSkip = 0;\n  var sweepBackoff = 0;")
# 3) 无变化时跳过整轮（dirty 标记由 MutationObserver 置位）
s = s.replace("""  function sweep() {
    if (sweepSkip) return;""",
"""  function sweep() {
    if (sweepSkip) { sweepSkip--; return; }
    if (!sweepDirty && Date.now() - lastSweep < 3000) { return; }   // 无变动时不重复全表扫描
    sweepDirty = false;
    lastSweep = Date.now();""")
s = s.replace("  var sweepAt = 0;", "  var sweepAt = 0;\n  var sweepDirty = true;\n  var lastSweep = 0;")
io.open(p, "w", encoding="utf-8").write(s)
print("PERF_PATCHED", "sweepDirty" in s, "sweepBackoff" in s)
