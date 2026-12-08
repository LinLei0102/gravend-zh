# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "    // 图标短码残留"
assert marker in s
add = """    // 独立的图标短码节点（如 milky_way）+ 相邻中文 → 清空
    if (/^:?[a-z0-9]+(?:_[a-z0-9]+)+:?$/i.test(raw.trim())) {
      var nb = (node.nextSibling && node.nextSibling.nodeValue) || "";
      var pb = (node.previousSibling && node.previousSibling.nodeValue) || "";
      if (/[\\u4e00-\\u9fff]/.test(nb + pb)) { node.nodeValue = ""; stats.exact++; return; }
    }
""" + marker
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("OK2")
