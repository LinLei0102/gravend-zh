import re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower() for k in d}
cands = set()
for m in re.finditer(r'(?:children|label|title|placeholder|heading|text):"([^"]{2,60})"', s):
    cands.add(m.group(1))
def ok(t):
    t = t.strip()
    if len(t) < 2 or not re.search(r"[A-Za-z]{2,}", t): return False
    if t.startswith("$") or "()" in t or "=>" in t: return False
    if re.fullmatch(r"[a-z0-9_./:-]+", t): return False
    return True
miss = sorted(t for t in cands if ok(t) and t.lower() not in low)
print("REMAINING_LITERALS", len(miss), "CHARS", sum(len(t) for t in miss))
print(json.dumps(miss[:20], ensure_ascii=False))
probe = ["Drops","Rewards on Victory","Gold:","XP:","Preview (Estimated)","Attacks","Encounter Chance:","Coords:","Drop:"]
print("PANEL", [(p, p in d) for p in probe])
