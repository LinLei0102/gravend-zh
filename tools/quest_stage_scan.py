# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
objs = json.load(io.open(os.path.join(BASE, "data/audit/quests.json"), encoding="utf-8"))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
low = set(k.lower() for k in d)
miss = set()
for o in objs:
    seg = s[o["at"]:o["at"] + 6000]
    for m in re.finditer(r'(?:desc|label|text|hint|title)\s*:\s*"((?:[^"\\]|\\.){4,240})"', seg):
        v = m.group(1)
        if re.search(r"[\u4e00-\u9fff]", v): continue
        if not re.search(r"[A-Za-z]", v): continue
        if v.lower() in low: continue
        miss.add(re.sub(r"\s+", " ", v).strip())
out = sorted(miss)
print("STAGE_MISSING", len(out))
io.open(os.path.join(BASE, "data/audit/quest_stage_missing.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:40]: print("  ", x[:90])
