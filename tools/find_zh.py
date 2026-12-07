# -*- coding: utf-8 -*-
import io, re
BASE = r"D:/自制产物/Gravend 汉化"
src = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for probe in ["存档管理", "导出存档", "导入存档"]:
    i = src.find(probe)
    print(probe, "at", i)
    if i > 0:
        print("  CTX:", src[max(0, i-160):i+60].replace("\n", " ")[:240])
