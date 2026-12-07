import os
BASE = r"D:/自制产物/Gravend 汉化"
b = open(os.path.join(BASE,"dist/assets/zh-dialogue-patch.js"), encoding="utf-8").read()
for probe in ["Each 10 DEF reduces incoming physical damage by 1.", "每 10 点防御可将受到的物理伤害减少 1。"]:
    print(probe[:40], "->", b.count(probe))
