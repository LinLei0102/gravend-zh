import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for probe in ["locales/zh-Hans/uiText/character.yml", "locales/zh-Hans/uiText/combatLog.yml", "locales/zh-Hans/uiText/stats.yml"]:
    i = s.find(probe)
    print("###", probe, i)
    if i > 0:
        print("   ", s[max(0,i-220):i+80].replace(chr(10)," | "))
        # enclosing map
        j = s.rfind("Object.assign({", 0, i)
        print("   MAP_START_DIST", i-j, "| head:", s[j:j+90].replace(chr(10)," "))
