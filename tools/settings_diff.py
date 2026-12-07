import os, yaml, json, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data/uiText/settings.yml")
ZH = os.path.join(BASE,"extracted/data/locales/zh-Hans/uiText/settings.yml")
print("EN_EXISTS", os.path.exists(EN), "ZH_EXISTS", os.path.exists(ZH))
def flat(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flat(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flat(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
ef = flat(yaml.safe_load(open(EN,encoding="utf-8")) or {})
zf = flat(yaml.safe_load(open(ZH,encoding="utf-8")) or {}) if os.path.exists(ZH) else {}
print("EN_KEYS", len(ef), "ZH_KEYS", len(zf))
miss = [k for k in ef if k not in zf]
print("MISSING", len(miss))
for k in miss[:12]: print("   ", k, "=", repr(ef[k])[:70])
