import os, json, collections, yaml, re
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
def flatten(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flatten(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flatten(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
DISPLAY = {"name","displayname","title","label","description","flavor","flavour","text","lore","blurb","tooltip","hint","summary","epithet","verb","message","msg","lines","line","body","prompt","header","subtitle","content","quote","note","tagline","effecttext","detail","details","paragraphs","paragraph"}
FULLFILES = ("jobMemories.yml","tutorialText.yml")
def leafkey(k):
    return re.split(r"[.\[]", k)[-1].replace("]","").lower()
todo=[]
for root,dirs,files in os.walk(EN):
    parts=root.replace(os.sep,"/").split("/")
    if "locales" in parts: continue
    for f in files:
        if not f.endswith(".yml"): continue
        rel=os.path.relpath(os.path.join(root,f),EN).replace(os.sep,"/")
        full = rel.endswith(FULLFILES)
        try: ef=flatten(yaml.safe_load(open(os.path.join(EN,rel),encoding="utf-8")) or {})
        except Exception: continue
        zhp=os.path.join(ZH,rel)
        try: zf=flatten(yaml.safe_load(open(zhp,encoding="utf-8")) or {}) if os.path.exists(zhp) else {}
        except Exception: zf={}
        for k,v in ef.items():
            if not isinstance(v,str) or not v.strip(): continue
            if not full and leafkey(k) not in DISPLAY: continue
            if not full and re.fullmatch(r"[a-z0-9_.:-]+", v): continue
            if k not in zf or (isinstance(zf[k],str) and zf[k].strip()==v.strip()):
                todo.append({"path":rel,"key":k,"en":v})
print("TODO",len(todo),"CHARS",sum(len(t["en"]) for t in todo))
print("BY_DIR",dict(collections.Counter(t["path"].split("/")[0] for t in todo)))
json.dump(todo,open(os.path.join(BASE,"data/todo.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=0)
for i,t in enumerate(todo[:6]): print(i, t["path"], "|", t["key"], "|", t["en"][:60])
