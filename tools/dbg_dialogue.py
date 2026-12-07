import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pats = ["entries.map", "dialogueEntries", "typewriter", "letterDelay", "choice.label", "children:t.text", "children:e.text", "children:[t.text"]
for kw in pats:
    ms = list(re.finditer(re.escape(kw), s))
    print("###", kw, len(ms))
    for m in ms[:2]:
        print("   ", s[max(0,m.start()-200):m.start()+200].replace(chr(10)," | ")[:400])
