import re, json, os, collections, sys
BT = chr(96)
BASE = r"D:/自制产物/Gravend 汉化"
js = open(os.path.join(BASE, "site-original", "_raw", "index-dyHaWIeK.js"), encoding="utf-8").read()
QUOTES = chr(34) + chr(39) + BT
out = []
i = 0
n = len(js)
while i < n:
    c = js[i]
    if c in QUOTES:
        q = c
        start = i + 1
        j = start
        buf = []
        while j < n:
            ch = js[j]
            if ch == chr(92):
                nxt = js[j+1] if j+1 < n else ""
                buf.append({"n":"\n","t":"\t","r":"\r"}.get(nxt, nxt))
                j += 2
                continue
            if ch == q:
                break
            buf.append(ch)
            j += 1
        raw = "".join(buf)
        out.append((q, start, j, raw))
        i = j + 1
        continue
    i += 1
print("LITERALS", len(out))
WORD = re.compile(r"[A-Za-z]")
def is_show(s):
    if len(s) < 2 or len(s) > 2000: return False
    if not WORD.search(s): return False
    if s.count(chr(10)) > 12: return False
    low = s.lower()
    for bad in ("http://", "https://", "url(", "rgba(", "@media", "border-", "flex-", "-webkit", "data:", "function(", "=>"):
        if bad in low[:40]: return False
    if re.fullmatch(r"[a-z0-9_\-/.:]+", s):
        if " " not in s and "-" not in s: return False
    if re.fullmatch(r"[A-Za-z0-9+/=]{20,}", s): return False
    if re.fullmatch(r"[\d.,%\s]+", s): return False
    return True
cand = collections.Counter(s for q, a, b, s in out if is_show(s))
print("UNIQUE_CAND", len(cand))
print("TOTAL_CHARS", sum(len(s) for s in cand))
yaml_blocks = [s for q, a, b, s in out if chr(10) in s and re.search(r"^\s*[a-zA-Z_]+:", s, re.M)]
print("YAML_BLOCKS", len(yaml_blocks))
items = [{"s": s, "n": cnt, "q": q} for s, cnt in cand.items()]
items.sort(key=lambda d: (-d["n"], d["s"]))
json.dump(items, open(os.path.join(BASE, "data", "strings_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("WROTE", len(items))
