import re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
for kw in ["src/data/uiText/", "uiText"]:
    ms = list(re.finditer(re.escape(kw), s))
    print("###", kw, len(ms))
    for m in ms[:6]:
        print("  ", s[max(0,m.start()-220):m.start()+120].replace(chr(10)," | ")[:340])
paths = sorted(set(re.findall(r'src/data/(?:locales/zh-Hans/)?uiText/[A-Za-z0-9_.-]+\.yml', s)))
print("UITEXT_PATHS", len(paths), paths[:20])
