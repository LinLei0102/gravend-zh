import os, yaml, json, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
rel = "dialogue/topics/51_fungalHearts.yml"
e = os.path.join(EN, rel.replace("/",os.sep)); z = os.path.join(ZH, rel.replace("/",os.sep))
print("EN", os.path.exists(e), "ZH", os.path.exists(z))
if os.path.exists(e):
    d = yaml.safe_load(open(e,encoding="utf-8"))
    print("EN_TYPE", type(d), list(d)[:10] if isinstance(d,dict) else len(d))
    print(json.dumps(d, ensure_ascii=False)[:800])
if os.path.exists(z):
    d = yaml.safe_load(open(z,encoding="utf-8"))
    print("ZH", json.dumps(d, ensure_ascii=False)[:500])
# overall zh dialogue files
zdir = os.path.join(ZH,"dialogue")
cnt = 0
for root,dirs,files in os.walk(zdir):
    cnt += len([f for f in files if f.endswith(".yml")])
print("ZH_DIALOGUE_FILES", cnt)
edir = os.path.join(EN,"dialogue")
cnt2 = 0
for root,dirs,files in os.walk(edir):
    cnt2 += len([f for f in files if f.endswith(".yml")])
print("EN_DIALOGUE_FILES", cnt2)
