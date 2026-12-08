# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
s = s.replace("if (/^[a-z0-9]+_{1,2}[\\u4e00-\\u9fff]/i.test(raw.trim())) {",
              "if (/^(?:[a-z0-9]+_){1,4}(?=[\\u4e00-\\u9fff])/i.test(raw.trim())) {")
s = s.replace('var cleaned = raw.replace(/^([a-z0-9]+_{1,2})(?=[\\u4e00-\\u9fff])/i, "");',
              'var cleaned = raw.replace(/^(?:[a-z0-9]+_){1,4}(?=[\\u4e00-\\u9fff])/i, "");')
s = s.replace("s = s.replace(/^[a-z0-9]+_{1,2}(?=[\\u4e00-\\u9fff])/i, \"\");",
              "s = s.replace(/^(?:[a-z0-9]+_){1,4}(?=[\\u4e00-\\u9fff])/i, \"\");")
io.open(p, "w", encoding="utf-8").write(s)
print("PATTERN_UPDATED")
