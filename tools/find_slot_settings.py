import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for pat in ["Use Slot", "Use slot", "共享设置", "shared settings", "Slot {", "copyShared", "adoptSlot"]:
    ms = list(re.finditer(re.escape(pat), s))
    print("###", pat, len(ms))
    for m in ms[:3]:
        print("   ", s[max(0,m.start()-180):m.start()+180].replace(chr(10)," | ")[:360])
