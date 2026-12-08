# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
for i, ln in enumerate(io.open(p, encoding="utf-8").read().split("\n"), 1):
    if "Tokens" in ln or "abilityZh(t)" in ln or "Deal damage" in ln:
        print(i, ln.strip()[:140])
