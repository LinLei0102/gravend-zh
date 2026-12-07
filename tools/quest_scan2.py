# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(os.path.join(BASE, "dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
BT = chr(96)
blocks = re.findall(BT + "([^" + BT + "]{80,60000})" + BT, s)
def isq(b):
    return bool(re.search(r"^\s*(objectives|reward|rewards|giver|prereq|unlocks)\s*:", b, re.M))
qb = [b for b in blocks if isq(b)]
print("QUEST_BLOCKS", len(qb), "of", len(blocks))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower(): v for k, v in d.items()}
def eng(x):
    x = x.strip().strip("'\"")
    if len(x) < 4: return None
    if re.search(r"[\u4e00-\u9fff]", x): return None
    if not re.search(r"[A-Za-z]", x): return None
    return x
FIELDS = re.compile(r"^\s*-?\s*(title|name|description|summary|objective|objectives|reward|rewards|step|steps|hint|log|text|label|flavor|dialogue)\s*:\s*(.+)$", re.I)
miss = {}
for b in qb:
    for line in b.split(chr(10)):
        m = FIELDS.match(line)
        if not m: continue
        v = m.group(2).strip()
        if v in (">", "|", ">-", "|-", ""): continue
        e = eng(v)
        if e and e.lower() not in low: miss[e] = 1
    # 列表项也算
    for line in b.split(chr(10)):
        m = re.match(r"^\s*-\s+(.+)$", line)
        if not m: continue
        e = eng(m.group(1))
        if e and e.lower() not in low and len(e) > 6: miss[e] = 1
out = sorted(miss)
print("MISSING", len(out))
io.open(os.path.join(BASE, "data/audit/quest_missing.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:20]: print("  ", x[:100])
