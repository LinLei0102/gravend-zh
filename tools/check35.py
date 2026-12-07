import os, re, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); PZ = os.path.join(BASE,"pristine_zh")
CJK = re.compile(r"[\u4e00-\u9fff]")
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dom_lines.json"), encoding="utf-8"))
for k, v in lines.items(): d.setdefault(k, v)
def norm(s): return re.sub(r"\s+", " ", s).strip()
idx = {norm(k) for k in d}
def flatten(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flatten(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flatten(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
DISPLAY = {"name","displayname","title","label","description","flavor","flavour","text","lore","blurb","tooltip","hint","summary","epithet","verb","message","msg","lines","line","body","prompt","header","subtitle","content","quote","note","tagline","paragraphs","paragraph"}
def leaf(k): return re.split(r"[.\[]", k)[-1].replace("]","").lower()
group = []
for root,dirs,files in os.walk(os.path.join(EN,"dialogue")):
    for f in sorted(files):
        if not f.endswith(".yml"): continue
        rel = os.path.relpath(os.path.join(root,f), EN).replace(os.sep,"/")
        if os.path.exists(os.path.join(PZ, rel.replace("/",os.sep))): continue
        group.append(rel)
print("SCHEMA_INCOMPATIBLE_FILES", len(group))
tot=0; cov=0; miss=[]
per = []
for rel in group:
    ef = flatten(yaml.safe_load(open(os.path.join(EN, rel.replace("/",os.sep)), encoding="utf-8")) or {})
    f_t=f_c=0
    for k,v in ef.items():
        if not isinstance(v,str) or not v.strip(): continue
        if leaf(k) not in DISPLAY: continue
        if re.fullmatch(r"[a-zA-Z0-9_.:/-]+", v.strip()) and not CJK.search(v): continue
        tot += 1; f_t += 1
        n = norm(v)
        ok = v.strip() in d or n in idx
        if not ok:
            parts = [p.strip() for p in v.split(chr(10)) if len(p.strip()) >= 8]
            ok = bool(parts) and all(norm(p) in idx for p in parts)
        if ok: cov += 1; f_c += 1
        else: miss.append((rel,k,v[:60]))
    per.append((rel, f_t, f_c))
print("KEYS", tot, "COVERED_BY_DOM", cov, "LEFT", len(miss))
print("FILES_ALL_COVERED", sum(1 for r,t,c in per if t and t==c), "/", len(per))
print("TOP_MISS", json.dumps(miss[:8], ensure_ascii=False)[:900])
