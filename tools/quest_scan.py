# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
b = os.path.join(BASE, "dist/assets/index-dyHaWIeK.js")
s = io.open(b, encoding="utf-8").read()
BT = chr(96)
blocks = re.findall(BT + "([^" + BT + "]{80,40000})" + BT, s)
print("BLOCKS", len(blocks))
KEY = re.compile(r"^(quests?|tasks?|missions?|title|name|description|summary|objective|objectives|reward|rewards|steps?|hint|log|entry|text|label)\s*:", re.I)
qblocks = [b_ for b_ in blocks if re.search(r"^\s*(quests?|title|objectives?|reward)", b_, re.M | re.I)]
print("QUEST_BLOCKS", len(qblocks))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower(): v for k, v in d.items()}
def eng(x):
    x = x.strip().strip("'\"")
    if len(x) < 4: return None
    if not re.search(r"[A-Za-z]", x): return None
    if re.search(r"[^\x00-\x7f]", x) and not re.search(r"[\u4e00-\u9fff]", x): return None
    if re.search(r"[\u4e00-\u9fff]", x): return None
    return x
missing = set()
for blk in qblocks:
    for line in blk.split(chr(10)):
        m = re.match(r"^\s*([A-Za-z_]+)\s*:\s*(.+)$", line)
        if not m: continue
        k, v = m.group(1), m.group(2).strip()
        if v in (">", "|", ">-", "|-"): continue
        e = eng(v)
        if e and e.lower() not in low: missing.add(e)
print("MISSING", len(missing))
out = sorted(missing)
io.open(os.path.join(BASE, "data/audit/quest_missing.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:25]: print("  ", x[:110])
