import re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
low = {k.lower() for k in d}
# 所有双引号字符串字面量
cands = set(re.findall(r'"([^"\\]{2,90})"', s))
def ok(t):
    t = t.strip()
    if len(t) < 3 or not re.search(r"[A-Za-z]{2,}", t): return False
    if t.lower() in low: return False
    if re.fullmatch(r"[a-z0-9_./:#%-]+", t): return False          # 标识符/路径/类名
    if re.search(r"[{}\[\]<>$=;|&]|=>|function|px\b|rgba|--", t): return False
    if "http" in t.lower() or ".yml" in t or ".js" in t: return False
    if not ((" " in t) or t[:1].isupper()): return False          # 单小写词跳过
    return True
items = sorted({t.strip() for t in cands if ok(t)})
print("CAND", len(cands), "SWEEP", len(items), "CHARS", sum(len(t) for t in items))
json.dump(items, open(os.path.join(BASE,"data/sweep.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(json.dumps(items[:25], ensure_ascii=False))
print("--- formula")
for m in list(re.finditer(r"Formula", s))[:3]:
    print("   ", s[max(0,m.start()-160):m.start()+120].replace(chr(10)," | ")[:280])
