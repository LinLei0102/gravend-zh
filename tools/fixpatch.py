import re, os
p = r"D:/自制产物/Gravend 汉化/tools/patch.py"
s = open(p, encoding="utf-8").read()
s = s.replace('    anchor = "locales/zh-Hans/" + cat + "/"\n    idx = text.find(anchor)',
              '    anchor = "locales/zh-Hans/" + cat + "/"\n    idx = text.find(anchor)\n    if idx < 0:\n        anchor = "locales/zh-Hans/" + rel\n        idx = text.find(anchor)')
open(p, "w", encoding="utf-8").write(s)
print("PATCHED_SCRIPT", "anchor = " in s)
