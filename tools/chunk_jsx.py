import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
src = json.load(open(os.path.join(BASE,"data/jsx_missing.json"), encoding="utf-8"))
def ok(t):
    t = t.strip()
    if len(t) < 3: return False
    if not re.search(r"[A-Za-z]{2,}", t): return False
    if re.fullmatch(r"[\s.,:;!?()\[\]{}<>/\\|*+=_#%$@~^&\-]+", t): return False
    if t.lower() in {"and","or","to","for","of","the","a","an","in","on","with","by","is","are","no","yes"}: return False
    if "()" in t or "=>" in t or "function" in t: return False
    return True
items = sorted({t.strip() for t in src if ok(t)})
print("CLEAN", len(items), "CHARS", sum(len(t) for t in items))
work = os.path.join(BASE, "work2"); os.makedirs(work, exist_ok=True)
chunks, cur, size = [], [], 0
for t in items:
    cur.append(t); size += len(t)
    if size >= 9000: chunks.append(cur); cur=[]; size=0
if cur: chunks.append(cur)
for i, c in enumerate(chunks):
    json.dump(c, open(os.path.join(work, "chunk_%02d.json" % i), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("CHUNKS", len(chunks), [len(c) for c in chunks])
