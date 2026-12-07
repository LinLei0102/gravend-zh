# -*- coding: utf-8 -*-
import io
BASE = r"D:/自制产物/Gravend 汉化"
src = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
i = src.find("settingsTools.yml")
print(src[i-60:i+1400])
