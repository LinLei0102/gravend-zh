import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
probe = ["Encounter Chance:","Encounter Chance: {p}%","Coords:","Coords: {v}","Drop:","Drops","Attacks","Rewards on Victory",
"Gold:","XP:","Preview (Estimated)","Avg hit (incl. job bonuses):","Raw DPS (vs HP):","Estimated time to kill:",
"You keep all gear, memories (XP), and abilities.","HP"]
for p in probe:
    print(("OK   " if p in d else "MISS "), repr(p), "->", repr(d.get(p))[:40])
