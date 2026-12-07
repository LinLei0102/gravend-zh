import os, json, collections, yaml
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE, "extracted/data"); ZH = os.path.join(EN, "locales/zh-Hans")
def flatten(o, p=""):
    out={}
    if isinstance(o, dict):
        for k,v in o.items(): out.update(flatten(v, (p+"."+str(k)) if p else str(k)))
    elif isinstance(o, list):
        for i,v in enumerate(o): out.update(flatten(v, p+"["+str(i)+"]"))
    else: out[p]=o
    return out
rows=collections.defaultdict(lambda: collections.Counter())
for root,dirs,files in os.walk(EN):
    parts=root.replace(os.sep,"/").split("/")
    if "locales" in parts: continue
    for f in files:
        if not f.endswith(".yml"): continue
        rel=os.path.relpath(os.path.join(root,f),EN).replace(os.sep,"/")
        top=rel.split("/")[0]
        try:
            ef=flatten(yaml.safe_load(open(os.path.join(EN,rel),encoding="utf-8")) or {})
        except Exception: rows[top]["parse_err"]+=1; continue
        keys=[k for k,v in ef.items() if isinstance(v,str) and v.strip()]
        rows[top]["files"]+=1; rows[top]["keys"]+=len(keys)
        zhp=os.path.join(ZH,rel)
        if not os.path.exists(zhp): rows[top]["no_zh"]+=1; rows[top]["missing"]+=len(keys); continue
        try: zf=flatten(yaml.safe_load(open(zhp,encoding="utf-8")) or {})
        except Exception: rows[top]["zh_parse_err"]+=1; continue
        for k in keys:
            if k not in zf: rows[top]["missing"]+=1
            elif isinstance(zf[k],str) and zf[k].strip()==ef[k].strip(): rows[top]["same"]+=1
print("TOP".ljust(24),"files  keys  missing  same  no_zh")
for top,c in sorted(rows.items(), key=lambda x:-x[1]["keys"]):
    print(top.ljust(24), str(c["files"]).rjust(4), str(c["keys"]).rjust(6), str(c["missing"]).rjust(7), str(c["same"]).rjust(5), str(c["no_zh"]).rjust(5))
