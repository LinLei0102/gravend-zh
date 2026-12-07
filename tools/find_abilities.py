import os, re
BASE = r"D:/自制产物/Gravend 汉化"
targets = ["Tough Skin", "Fast Recovery", "Sittin' on the Dock", "Show sources", "TILES VISITED"]
for t in targets:
    hits = []
    for root, dirs, files in os.walk(os.path.join(BASE,"extracted/data")):
        for f in files:
            if not f.endswith(".yml"): continue
            p = os.path.join(root,f)
            try: s = open(p, encoding="utf-8").read()
            except Exception: continue
            if t in s: hits.append(os.path.relpath(p, os.path.join(BASE,"extracted/data")))
    b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
    print("###", t, "| yml", len(hits), hits[:3], "| bundle", b.count(t))
