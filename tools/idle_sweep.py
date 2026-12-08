# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
start = s.index("    if (!sweepTimer) sweepTimer = setInterval(function () {")
end = s.index("    }, 600);", start) + len("    }, 600);")
new = """    if (!sweepTimer) {
      // 空闲时扫描：避免与存档/战斗等长任务抢主线程
      var tick = function () {
        var t0 = (window.performance && performance.now) ? performance.now() : Date.now();
        try { sweep(); } catch (e) {}
        var dt = ((window.performance && performance.now) ? performance.now() : Date.now()) - t0;
        window.__zhSweepMs = dt;
        if (dt > 60) sweepBackoff = Math.min(6, sweepBackoff + 1);
        else if (dt < 20 && sweepBackoff > 0) sweepBackoff--;
        if (sweepBackoff) sweepSkip = sweepBackoff;
        setTimeout(tick, 600 + sweepBackoff * 400);
      };
      sweepTimer = 1;
      if (window.requestIdleCallback) requestIdleCallback(function () { tick(); }, { timeout: 1500 });
      else setTimeout(tick, 600);
    }"""
s = s[:start] + new + s[end:]
io.open(p, "w", encoding="utf-8").write(s)
print("IDLE_SWEEP_OK")
