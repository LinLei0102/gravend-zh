import json, os, re, yaml
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower(): k for k in d}
probes = ["Lurker HP","Your HP","Enemy Timer","Your Timer","Enemy Hit Chance","Your Attack Chance","Enemy Attacks",
"Physical","Magic","Hit","Crit","Crit Mult","Spells: Off","Auto-cast off","Preview:","Cost:","Available:",
"100 Steps Remaining","Pause","Resume","Continue after fights","Use the compass to travel","Activity","Filter",
"Show timestamps","Clear Log","Last Combat","Recent Activity","Clear","Location","Overlay: Tier","Art","Active Quest",
"Quest Log","Quests","Tutorial","Active","Next step:","Splinter Defense"]
hit = [p for p in probes if p.lower() in low]
miss = [p for p in probes if p.lower() not in low]
print("HIT", hit)
print("MISS", miss)
# 在 en yml 里搜这些词
for t in ["Splinter Defense", "Use the compass to travel", "STEPS REMAINING", "Clear Log"]:
    found = []
    for root, dirs, files in os.walk(os.path.join(BASE,"extracted/data")):
        if "locales" in root: continue
        for f in files:
            if not f.endswith(".yml"): continue
            p = os.path.join(root,f)
            try: s = open(p, encoding="utf-8").read()
            except Exception: continue
            if t in s: found.append(os.path.relpath(p, os.path.join(BASE,"extracted/data")))
    print("YML", t, found[:3])
