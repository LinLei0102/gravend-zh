# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "    // 英文复数后缀"
assert marker in s
add = """    // 图标短码残留："milky_way_日光辐照" → "日光辐照"（纯中文节点也要处理）
    if (/^[a-z0-9]+_{1,2}[\\u4e00-\\u9fff]/i.test(raw.trim())) {
      var cleaned = raw.replace(/^([a-z0-9]+_{1,2})(?=[\\u4e00-\\u9fff])/i, "");
      if (cleaned !== raw) { node.nodeValue = cleaned; stats.exact++; return; }
    }
""" + marker
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("SWAPTEXT_RULE_OK")
