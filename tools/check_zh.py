import os, re, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
CJK = re.compile(r"[\u4e00-\u9fff]")
SKIP_PATH = re.compile(r"(condition|effect|args|requirements|prereqs|onAccept|onComplete|onTick|onExpire|dropTable|attackTable|combatMods\.[a-zA-Z]+\.[a-zA-Z]+\.(kind|id|type)|action|statusId|itemId|jobId|questId|targetCoord)$")
IDENT = re.compile(r"^[a-zA-Z0-9_.:/-]+$")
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
tot=0; zh=0; res=[]
for root,dirs,files in os.walk(EN):
    parts = root.replace(os.sep,"/").split("/")
    if "locales" in parts: continue
    for f in files:
        if not f.endswith(".yml"): continue
        rel = os.path.relpath(os.path.join(root,f), EN).replace(os.sep,"/")
        try: ef = flatten(yaml.safe_load(open(os.path.join(root,f),encoding="utf-8")) or {})
        except Exception: continue
        zp = os.path.join(ZH, rel.replace("/",os.sep))
        zf = flatten(yaml.safe_load(open(zp,encoding="utf-8")) or {}) if os.path.exists(zp) else {}
        for k,v in ef.items():
            if not isinstance(v,str) or not v.strip(): continue
            if leaf(k) not in DISPLAY: continue
            if IDENT.match(v.strip()) and not CJK.search(v): continue
            if SKIP_PATH.search(k): continue
            tot += 1
            zv = zf.get(k)
            if isinstance(zv,str) and CJK.search(zv): zh += 1
            else: res.append((rel,k,v[:50]))
print("DISPLAY_KEYS", tot, "ZH", zh, "UNTRANSLATED", len(res), "COVERAGE %.1f%%" % (100.0*zh/max(1,tot)))
import collections
print("BY_DIR", dict(collections.Counter(r[0].split("/")[0] for r in res)))
json.dump(res, open(os.path.join(BASE,"data/residual.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
for r in res[:10]: print("  ", r)
