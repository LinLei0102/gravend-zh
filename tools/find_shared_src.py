import os, re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for probe in ["复制某个存档的显示", "Use Slot {slot}'s settings", "共享设置"]:
    i = s.find(probe)
    print("###", probe, "idx", i)
    if i > 0:
        # 找最近的上一个 yml key
        j = s.rfind('.yml"', 0, i)
        print("   prev_key", s[max(0,j-60):j+6].replace(chr(10)," "))
        k = s.rfind('"src/data/locales/zh-Hans', 0, i)
        print("   zh_key_before", s[max(0,k):k+90] if k>0 else None, "dist", i-k if k>0 else None)
