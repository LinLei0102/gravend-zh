import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
probes = ["LURKER HP","YOUR HP","ENEMY TIMER","YOUR TIMER","ENEMY HIT CHANCE","YOUR ATTACK CHANCE","ENEMY ATTACKS",
"Physical","Magic","Hit","Crit","Crit Mult","Damage:","Crit:","Spells: Off","Auto-cast off","Auto-cast is off",
"Preview:","Cost:","Available:","Empty · assign from Inventory","No effects on enemy.","No temporary negative effects.",
"100 STEPS REMAINING","Pause","Resume","Continue after fights","Use the compass to travel","ACTIVITY","Filter","All",
"Show timestamps","Clear Log","Last Combat","Recent Activity","Clear","LOCATION","OVERLAY: TIER","ART","ACTIVE QUEST",
"QUEST LOG","Quests","TUTORIAL","ACTIVE","Next step:","Splinter Defense","Death is not the end. Your journey continues. This panel tracks your life and mana."]
hit, miss = [], []
for p in probes:
    (hit if p in d else miss).append(p)
print("HIT", len(hit), hit)
print("MISS", len(miss), miss)
