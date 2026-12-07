import os, yaml, re, json, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
CJK = re.compile(r"[\u4e00-\u9fff]")
LAT = re.compile(r"[A-Za-z]{3,}")
def flat(o,p=""):
    out={}
    if isinstance(o,dict):
        for k,v in o.items(): out.update(flat(v,(p+"."+str(k)) if p else str(k)))
    elif isinstance(o,list):
        for i,v in enumerate(o): out.update(flat(v,p+"["+str(i)+"]"))
    else: out[p]=o
    return out
DISPLAY = {"name","displayname","title","label","description","flavor","flavour","text","lore","blurb","tooltip","hint","summary","epithet","verb","message","msg","lines","line","body","prompt","header","subtitle","content","quote","note","tagline","paragraphs","paragraph","heading","reset","apply","cancel","pendingnote","placeholder","searchplaceholder","empty","toggle","off","on","value","unit","suffix","prefix"}
def leaf(k): return re.split(r"[.\[]", k)[-1].replace("]","").lower()
rows=[]
for root,dirs,files in os.walk(ZH):
    for f in files:
        if not f.endswith(".yml"): continue
        zp=os.path.join(root,f); rel=os.path.relpath(zp,ZH).replace(os.sep,"/")
        try: zf=flat(yaml.safe_load(open(zp,encoding="utf-8")) or {})
        except Exception: continue
        for k,v in zf.items():
            if not isinstance(v,str) or not v.strip(): continue
            if leaf(k) not in DISPLAY: continue
            if CJK.search(v) or not LAT.search(v): continue
            rows.append({"path":rel,"key":k,"zh":v})
print("UNTRANSLATED_VALUES", len(rows), "CHARS", sum(len(r["zh"]) for r in rows))
print("BY_DIR", dict(collections.Counter(r["path"].split("/")[0] for r in rows)))
json.dump(rows, open(os.path.join(BASE,"data/zh_english_values.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
for r in rows[:10]: print("  ", r["path"], "|", r["key"], "|", r["zh"][:60])
print("--- JS label check")
b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
i = b.find("Gameplay content scale")
print(b[max(0,i-200):i+160].replace(chr(10)," | "))
