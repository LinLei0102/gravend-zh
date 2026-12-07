import os, re, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
src = open(os.path.join(BASE,"site-original/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pairs = [(p, v) for p, v in re.findall('"([^"]*[.]yml)":([A-Za-z_$][A-Za-z0-9_$]*)', src) if "locales/zh-Hans" in p]
orig = {}
for p, v in pairs:
    orig.setdefault(p.split("locales/zh-Hans/",1)[1], p)
dia = [k for k in orig if k.startswith("dialogue/")]
print("ORIG_ZH_DIALOGUE", len(dia), dia[:5])
st = [k for k in orig if k.startswith("statuses/")]
print("ORIG_ZH_STATUSES", len(st), st[:5])
ZH = os.path.join(BASE,"extracted/data/locales/zh-Hans")
if dia:
    p = os.path.join(ZH, dia[0].replace("/",os.sep))
    print("DIA_FILE", dia[0], os.path.exists(p))
    if os.path.exists(p): print(json.dumps(yaml.safe_load(open(p,encoding="utf-8")), ensure_ascii=False)[:600])
if st:
    p = os.path.join(ZH, st[0].replace("/",os.sep))
    print("ST_FILE", st[0], os.path.exists(p))
    if os.path.exists(p): print(open(p,encoding="utf-8").read()[:400])
