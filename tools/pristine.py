import re, os, collections
BS=chr(92); BT=chr(96); NL=chr(10); TAB=chr(9)
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pairs = re.findall('"([^"]*[.]yml)":([A-Za-z_$][A-Za-z0-9_$]*)', src)
pairs = [(p, v) for p, v in pairs if "data/" in p]
def parse_from(pos, q):
    k = pos + 1; out = []; n = len(src)
    while k < n:
        c = src[k]
        if c == BS: out.append(src[k:k+2]); k += 2; continue
        if c == q: return "".join(out), k + 1
        out.append(c); k += 1
    return None, pos
need = sorted(set(v for _, v in pairs)); lit = {}
for var in need:
    got = None
    for m in re.finditer("(?<![A-Za-z0-9_$])" + re.escape(var) + "[ ]*=[ ]*", src):
        qpos = m.end()
        if qpos >= len(src): break
        q = src[qpos]
        if q not in {chr(34), chr(39), BT}: continue
        raw, _ = parse_from(qpos, q)
        if raw is None or len(raw) < 10: continue
        got = raw.replace(BS+"n", NL).replace(BS+"t", TAB).replace(BS+'"','"').replace(BS+"'","'").replace(BS+BS,BS)
        break
    if got: lit[var] = got
out = os.path.join(BASE, "pristine_zh")
n = 0
for path, var in pairs:
    if var not in lit or "locales/zh-Hans" not in path: continue
    rel = path.split("locales/zh-Hans/", 1)[1]
    if path.startswith("../"): pass
    dest = os.path.join(out, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8", newline=NL).write(lit[var]); n += 1
print("PRISTINE_ZH", n)
