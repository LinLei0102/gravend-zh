# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
# 1) polish：中文文本里去掉 :xxx: 短码
marker = "  function polish(s) {"
add = marker + """
    // 中文文本里的 emoji 短码（:milky_way: 等）直接去掉
    if (/[\u4e00-\u9fff]/.test(s) && /:[a-z0-9_]{2,}:/.test(s)) {
      s = s.replace(/[ \t]*:[a-z0-9_]{2,}:[ \t]*/gi, " ").replace(/[ \t]{2,}/g, " ").trim();
    }"""
assert marker in s
s = s.replace(marker, add, 1)
# 2) swapText：独立短码节点 + 相邻中文 → 清空
marker2 = "    // 独立的图标短码节点"
add2 = """    // 独立 emoji 短码节点（:xxx:）+ 相邻中文 → 清空
    if (/^:[a-z0-9_]{2,}:$/i.test(raw.trim())) {
      var nb2 = (node.nextSibling && node.nextSibling.nodeValue) || "";
      var pb2 = (node.previousSibling && node.previousSibling.nodeValue) || "";
      if (/[\u4e00-\u9fff]/.test(nb2 + pb2)) { node.nodeValue = ""; stats.exact++; return; }
    }
""" + marker2
assert marker2 in s
s = s.replace(marker2, add2, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("SHORTCODE_RULES_OK")
