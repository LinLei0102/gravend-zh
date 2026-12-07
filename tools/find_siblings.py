import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
frags = ["brace yourself", "iron resolve", "cannot gather", "available for", "only change jobs",
         "You strike", "You swing", "You hurl", "You cast", "You gather"]
seen = set()
for f in frags:
    for m in re.finditer(re.escape(f), s):
        st = s.rfind('"', 0, m.start()); en = s.find('"', m.end())
        if st < 0 or en < 0: continue
        v = s[st+1:en]
        if v in seen or len(v) < 10 or len(v) > 200: continue
        seen.add(v)
        tag = "OK " if v in d else "MISS"
        print(tag, "|", f, "|", v[:120])
