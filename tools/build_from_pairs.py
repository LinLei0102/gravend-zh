import os, yaml, re, json, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
CJK = re.compile(r"[\u4e00-\u9fff]")
def flat(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flat(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flat(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_.:\[\]-]*$")
pairs = {}
conflict = collections.Counter()
for root,dirs,files in os.walk(EN):
    parts = root.replace(os.sep,"/").split("/")
    if "locales" in parts: continue
    for f in files:
        if not f.endswith(".yml"): continue
        rel = os.path.relpath(os.path.join(root,f), EN).replace(os.sep,"/")
        zp = os.path.join(ZH, rel.replace("/",os.sep))
        if not os.path.exists(zp): continue
        try:
            ef = flat(yaml.safe_load(open(os.path.join(root,f),encoding="utf-8")) or {})
            zf = flat(yaml.safe_load(open(zp,encoding="utf-8")) or {})
        except Exception: continue
        for k, ev in ef.items():
            zv = zf.get(k)
            if not isinstance(ev,str) or not isinstance(zv,str): continue
            e = ev.strip(); z = zv.strip()
            if not e or not z or e == z: continue
            if not CJK.search(z): continue
            if not re.search(r"[A-Za-z]{2,}", e): continue
            if len(e) < 3 or len(e) > 400: continue
            if IDENT.match(e): continue
            if e in pairs and pairs[e] != z: conflict[e] += 1; continue
            pairs[e] = z
print("PAIRS", len(pairs), "CONFLICTS", len(conflict))
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
added = 0
for e, z in pairs.items():
    if e not in d: d[e] = z; added += 1
json.dump(d, open(os.path.join(BASE,"data/dom_dict2.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", added, "TOTAL", len(d))
