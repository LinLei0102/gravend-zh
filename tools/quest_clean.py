# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
objs = json.load(io.open(os.path.join(BASE, "data/audit/quests.json"), encoding="utf-8"))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
low = set(k.lower() for k in d)
miss = set()
def add(txt):
    if not txt: return
    for part in re.split(r"\n| \| ", txt):
        p = part.strip().strip('"').strip()
        if len(p) < 8: continue
        if not p[0].isalpha(): continue
        if not re.search(r"[A-Za-z]", p): continue
        if re.search(r"[\u4e00-\u9fff]", p): continue
        if p.lower() in low: continue
        miss.add(re.sub(r"\s+", " ", p))
for o in objs:
    add(o.get("title")); add(o.get("description")); add(o.get("rewards"))
    for x in o.get("msgs") or []: add(x)
    for x in o.get("completionText") or []: add(x)
    for x in o.get("rewardText") or []: add(x)
out = sorted(miss, key=lambda x: (-len(x)))
print("CLEAN_MISSING", len(out))
io.open(os.path.join(BASE, "data/audit/quest_clean.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:12]: print("  ", len(x), x[:95])
