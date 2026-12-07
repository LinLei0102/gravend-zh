import re, os, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for kw in ["is not allowed to modify status data", "overlay must contain a top-level", "is missing a non-empty string id"]:
    ms = list(re.finditer(re.escape(kw), src))
    print("###", kw, len(ms))
    for m in ms[:2]:
        print("   ", src[max(0,m.start()-700):m.start()+200].replace(chr(10)," | ")[:900])
