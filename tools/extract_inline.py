import re, os, collections
BS=chr(92); BT=chr(96); NL=chr(10); TAB=chr(9)
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
def parse_from(pos, q):
    k = pos + 1; out = []; n = len(src)
    while k < n:
        c = src[k]
        if c == BS: out.append(src[k:k+2]); k += 2; continue
        if c == q: return "".join(out), k + 1
        out.append(c); k += 1
    return None, pos
cnt = collections.Counter(); done = set()
for m in re.finditer('"([^"]*[.]yml)":', src):
    key = m.group(1)
    if "data/" not in key: continue
    qpos = m.end()
    q = src[qpos]
    if q not in {chr(34), chr(39), BT}: continue
    raw, _ = parse_from(qpos, q)
    if raw is None or len(raw) < 5: continue
    if key in done: continue
    done.add(key)
    txt = raw.replace(BS+"n", NL).replace(BS+"t", TAB).replace(BS+'"', '"').replace(BS+"'", "'").replace(BS+BS, BS)
    p = key.replace("../../", "").replace("src/data/", "data/")
    dest = os.path.join(BASE, "extracted", p.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest): cnt["skip_exists"] += 1; continue
    open(dest, "w", encoding="utf-8", newline=NL).write(txt)
    cnt["inline"] += 1; cnt["zh" if "locales/zh-Hans" in key else "en"] += 1
print("DONE", dict(cnt))
print("UITEXT_EN", [k for k in done if "uiText" in k and "zh-Hans" not in k][:20])
print("UITEXT_ZH", [k for k in done if "uiText" in k and "zh-Hans" in k][:20])
