import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for m in re.finditer(r"\blanguage[.]zhHans", s):
    i = m.start()
    # walk back to the nearest 'e&&' before it
    seg = s[max(0,i-700):i]
    j = seg.rfind("e&&")
    print("SITE", i, "| gate:", repr(seg[j:j+40]) if j>=0 else "NOT_FOUND")
    print("   ctx:", repr(seg[j-30:j+120]) if j>=0 else "")
