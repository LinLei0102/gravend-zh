import os, yaml, json, collections
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
p = "jobs/definitions/movement/wanderer.yml"
fp = os.path.join(EN, p.replace("/",os.sep)); zfp = os.path.join(ZH, p.replace("/",os.sep))
print("EN_EXISTS", os.path.exists(fp), "ZH_EXISTS", os.path.exists(zfp))
if os.path.exists(fp):
    e = yaml.safe_load(open(fp,encoding="utf-8")); print("EN", {k:e[k] for k in list(e)[:5]})
if os.path.exists(zfp):
    z = yaml.safe_load(open(zfp,encoding="utf-8")); print("ZH", {k:z[k] for k in list(z)[:5]})
jm = os.path.join(EN,"jobMemories.yml"); jmz = os.path.join(ZH,"jobMemories.yml")
print("JM", os.path.exists(jm), os.path.exists(jmz))
if os.path.exists(jmz):
    z = yaml.safe_load(open(jmz,encoding="utf-8"))
    print("JM_ZH_KEYS", list(z.keys())[:6])
    print("JM_SAMPLE", json.dumps(z.get("jobMemories",{}), ensure_ascii=False)[:300])
