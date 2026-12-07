import re, os
BS=chr(92); BT=chr(96); NL=chr(10); TAB=chr(9)
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
pat = "([A-Za-z_$][A-Za-z0-9_$]*)\\(([A-Za-z_$][A-Za-z0-9_$]*),[ ]*\"([^\"]*[.]yml)\""
calls = re.findall(pat, src)
print("CALLS", len(calls), calls[:5])
def parse_from(pos, q):
    k = pos + 1; out = []; n = len(src)
    while k < n:
        c = src[k]
        if c == BS: out.append(src[k:k+2]); k += 2; continue
        if c == q: return "".join(out), k + 1
        out.append(c); k += 1
    return None, pos
def resolve(var):
    for m in re.finditer("(?<![A-Za-z0-9_$])" + re.escape(var) + "[ ]*=[ ]*", src):
        qpos = m.end()
        if qpos >= len(src): break
        q = src[qpos]
        if q not in {chr(34), chr(39), BT}: continue
        raw, _ = parse_from(qpos, q)
        if raw and len(raw) > 10:
            return raw.replace(BS+"n", NL).replace(BS+"t", TAB).replace(BS+'"','"').replace(BS+"'","'").replace(BS+BS,BS)
    return None
seen = {}
for fn, var, path in calls:
    if path in seen: continue
    if "data/" not in path: continue
    txt = resolve(var)
    if not txt: continue
    seen[path] = txt
print("RESOLVED", len(seen))
for p in sorted(seen)[:40]: print("  ", p, len(seen[p]))
for path, txt in seen.items():
    rel = path.replace("src/data/", "data/")
    dest = os.path.join(BASE, "extracted", rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8", newline=NL).write(txt)
