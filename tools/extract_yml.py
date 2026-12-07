import re, os, collections
BS = chr(92); BT = chr(96); NL = chr(10); TAB = chr(9)
BASE = r"D:/自制产物/Gravend 汉化"
src = open(os.path.join(BASE, "site-original/_raw/index-dyHaWIeK.js"), encoding="utf-8").read()
pairs = re.findall('"([^"]*(?:src/data|[.][.]/[.][.]/data)[^"]*[.]yml)":([A-Za-z_$][A-Za-z0-9_$]*)', src)
need = sorted(set(v for _, v in pairs))
def parse_from(pos, q):
    k = pos + 1; out = []
    n = len(src)
    while k < n:
        c = src[k]
        if c == BS:
            out.append(src[k:k+2]); k += 2; continue
        if c == q:
            return "".join(out), k + 1
        out.append(c); k += 1
    return None, pos
lit = {}
unresolved = []
for var in need:
    got = None
    for m in re.finditer("(?<![A-Za-z0-9_$])" + re.escape(var) + "[ ]*=[ ]*", src):
        qpos = m.end()
        if qpos >= len(src): break
        q = src[qpos]
        if q not in {chr(34), chr(39), BT}: continue
        raw, endp = parse_from(qpos, q)
        if raw is None: continue
        raw = raw.replace(BS+"n", NL).replace(BS+"t", TAB).replace(BS+'"', '"').replace(BS+"'", "'").replace(BS+BS, BS)
        if raw.count(":") >= 1 and len(raw) > 10:
            got = raw; break
    if got is None: unresolved.append(var)
    else: lit[var] = got
print("RESOLVED", len(lit), "UNRESOLVED", len(unresolved), unresolved[:8])
def norm(p):
    return p.replace("../../", "").replace("src/data/", "data/")
outroot = os.path.join(BASE, "extracted")
cnt = collections.Counter(); missing = []
for path, var in pairs:
    if var not in lit:
        missing.append(path); continue
    dest = os.path.join(outroot, norm(path).replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8", newline=NL).write(lit[var])
    cnt["zh" if "locales/zh-Hans" in path else "en"] += 1
print("WRITTEN", dict(cnt), "MISSING", len(missing), missing[:8])
