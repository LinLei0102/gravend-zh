# -*- coding: utf-8 -*-
import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()

anchor = "  var stats = { exact: 0, template: 0, nodes: 0, skipped: 0, misses: [] };"
add = anchor + """
  var NO_WRITE = false;
  try { NO_WRITE = localStorage.getItem("zh.k.write") === "1"; } catch (e) {}
  var NO_HOOK = false;
  try { NO_HOOK = localStorage.getItem("zh.k.hook") === "1"; } catch (e) {}"""
assert anchor in s and "NO_WRITE" not in s
s = s.replace(anchor, add, 1)

s = s.replace("  function setTextInPlace(el, out) {\n    try {",
              "  function setTextInPlace(el, out) {\n    if (NO_WRITE) return;\n    try {", 1)
s = s.replace("  function setTextStyled(el, out) {\n    try {",
              "  function setTextStyled(el, out) {\n    if (NO_WRITE) return;\n    try {", 1)
io.open(p, "w", encoding="utf-8").write(s)
print("KNOBS_ADDED", "NO_WRITE" in s, "NO_HOOK" in s)
