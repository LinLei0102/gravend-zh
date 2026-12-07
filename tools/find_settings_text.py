import os, re
BASE = r"D:/自制产物/Gravend 汉化"
targets = ["Gameplay content scale", "Apply sidebar scale", "Shared by every save", "Dimmer"]
for t in targets:
    hits = []
    for root, dirs, files in os.walk(os.path.join(BASE, "extracted/data")):
        for f in files:
            if not f.endswith(".yml"): continue
            p = os.path.join(root, f)
            try: s = open(p, encoding="utf-8").read()
            except Exception: continue
            if t in s: hits.append(os.path.relpath(p, os.path.join(BASE,"extracted/data")))
    print("###", t, "yml_hits", len(hits), hits[:4])
    b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
    print("   bundle_count", b.count(t))
