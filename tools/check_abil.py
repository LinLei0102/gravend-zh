import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
probes = ["+15 DEF while equipped.", "Restores +1 HP per step.",
"Gain +10 Stamina for 60 seconds. Costs 1 MP. Does not restore HP. Carries over between Job changes.",
"6-second cooldown. Strike with whatever the road provides, dealing light STR-based damage. On trapped tiles, turn the danger against your enemy for much higher damage. Ignores DEF."]
for p in probes:
    print(("OK  " if p in d else "MISS"), p[:70], "->", (d.get(p) or "")[:40])
