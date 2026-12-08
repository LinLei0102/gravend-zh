# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "    // 独立 emoji 短码节点"
add = """    // 含短码的中文节点：即使没有译文也去掉短码
    if (/:[a-z0-9_]{2,}:/i.test(raw) && /[\u4e00-\u9fff]/.test(raw)) {
      var sc2 = raw.replace(/[ \t]*:[a-z0-9_]{2,}:[ \t]*/gi, " ").replace(/[ \t]{2,}/g, " ").trim();
      if (sc2 !== raw.trim()) { node.nodeValue = sc2; stats.exact++; return; }
    }
""" + marker
assert marker in s
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("OK")
