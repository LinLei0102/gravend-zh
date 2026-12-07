import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\b(name|title|description|passiveDescription|passive|label|hint|flavor|effect|logTemplate|rewardText):"((?:[^"\\]|\\.){3,400})"')
groups = {"enemy": [], "gear": [], "skill": [], "other": []}
seen = set()
for m in pat.finditer(s):
    val = m.group(2)
    if val in seen or val in d: continue
    if not re.search(r'[A-Za-z]{3,}', val) or re.search(r'[\u4e00-\u9fff]', val): continue
    if val.startswith(("http", "/", "#", ".")): continue
    seen.add(val)
    win = s[max(0, m.start()-600):m.start()+600]
    if "maxHP:" in win and ("attackSpeed" in win or "lurker" in win): groups["enemy"].append(val)
    elif "slot:" in win or "grantsAbility" in win or "equipSlot" in win: groups["gear"].append(val)
    elif "cooldown" in win.lower() or "apCost" in win or "manaCost" in win: groups["skill"].append(val)
    else: groups["other"].append(val)
for k, v in groups.items():
    print(k, len(v))
json.dump(groups, open(os.path.join(BASE,"data/data_groups.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ENEMY_SAMPLE", groups["enemy"][:15])
print("GEAR_SAMPLE", groups["gear"][:10])
print("SKILL_SAMPLE", groups["skill"][:10])
