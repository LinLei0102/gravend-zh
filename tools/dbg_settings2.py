import os
BASE = r"D:/自制产物/Gravend 汉化"
b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
for probe in ["遮暗", "玩法内容缩放", "顶部 HUD 缩放", "缩放五个桌面玩法界面", "Dimmer", "sections:", "uiGameplayScalePercent"]:
    print(repr(probe), b.count(probe))
i = b.find("uiGameplayScalePercent")
print("CTX", b[max(0,i-300):i+300].replace(chr(10)," | ")[:600])
