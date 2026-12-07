import os, re, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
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
tot=0; zh=0; dom=0; left=[]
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
            if re.fullmatch(r"[a-zA-Z0-9_.:/-]+", v.strip()) and not CJK.search(v): continue
            tot += 1
            zv = zf.get(k)
            if isinstance(zv,str) and CJK.search(zv): zh += 1; continue
            n = norm(v)
            if v.strip() in d or n in idx:
                dom += 1
            else:
                parts = [p.strip() for p in v.split(chr(10)) if len(p.strip()) >= 8]
                if parts and all(norm(p) in idx for p in parts): dom += 1
                else: left.append((rel,k,v[:70]))
print("TOTAL", tot, "YAML_ZH", zh, "DOM_PATCHED", dom, "LEFT", len(left))
print("EFFECTIVE_COVERAGE %.1f%%" % (100.0*(zh+dom)/tot))
json.dump(left, open(os.path.join(BASE,"data/left.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(json.dumps(left[:5], ensure_ascii=False)[:600])
