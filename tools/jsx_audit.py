import re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower() for k in d}
cands = set()
for m in re.finditer(r'children:"([^"]{2,80})"', s):
    cands.add(m.group(1))
for m in re.finditer(r'label:"([^"]{2,60})"', s):
    cands.add(m.group(1))
for m in re.finditer(r'placeholder:"([^"]{2,80})"', s):
    cands.add(m.group(1))
def disp(t):
    if not re.search(r"[A-Za-z]{2,}", t): return False
    if re.fullmatch(r"[a-z0-9_./:-]+", t): return False
    if t.startswith("$") or "()" in t: return False
    return True
c = sorted(t for t in cands if disp(t))
missing = [t for t in c if t.lower() not in low]
print("LITERALS", len(c), "MISSING", len(missing))
print(json.dumps(missing[:40], ensure_ascii=False))
json.dump(missing, open(os.path.join(BASE,"data/jsx_missing.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
