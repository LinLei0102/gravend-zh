import os, yaml, re, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data/uiText")
ZH = os.path.join(BASE,"extracted/data/locales/zh-Hans/uiText")
CJK = re.compile(r"[\u4e00-\u9fff]")
def flat(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flat(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flat(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
print(f"{'file':<38}{'keys':>6}{'zh':>6}{'miss':>6}")
tot=collections.Counter()
for root,dirs,files in os.walk(EN):
    for f in sorted(files):
        if not f.endswith(".yml"): continue
        p=os.path.join(root,f); rel=os.path.relpath(p,EN).replace(os.sep,"/")
        ef=flat(yaml.safe_load(open(p,encoding="utf-8")) or {})
        zp=os.path.join(ZH,rel.replace("/",os.sep))
        zf=flat(yaml.safe_load(open(zp,encoding="utf-8")) or {}) if os.path.exists(zp) else {}
        ks=[k for k,v in ef.items() if isinstance(v,str) and any(c.isalpha() for c in v) and len(v)>2]
        good=sum(1 for k in ks if isinstance(zf.get(k),str) and CJK.search(zf[k]))
        if len(ks)>10:
            print(f"{rel:<38}{len(ks):>6}{good:>6}{len(ks)-good:>6}")
            tot["k"]+=len(ks); tot["g"]+=good
print("TOTAL", dict(tot), "%.1f%%" % (100.0*tot["g"]/max(1,tot["k"])))
