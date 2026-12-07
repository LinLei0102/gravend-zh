import os, yaml, re
BASE = r"D:/自制产物/Gravend 汉化"
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
p = "items/food/realEnCroute.yml"
fp = os.path.join(ZH, p.replace("/", os.sep))
print("EXISTS", os.path.exists(fp))
print(open(fp, encoding="utf-8").read()[:500] if os.path.exists(fp) else "-")
en = yaml.safe_load(open(os.path.join(BASE,"extracted/data",p.replace("/",os.sep)), encoding="utf-8"))
print("EN_KEYS", list(en.keys()))
print("EN_USE", en.get("use"))
fp2 = os.path.join(ZH, "towns/definitions/bohemia.yml")
print("TOWN_EXISTS", os.path.exists(fp2))
if os.path.exists(fp2):
    t = yaml.safe_load(open(fp2, encoding="utf-8"))
    print("TOWN_TYPE", type(t), list(t.keys())[:6])
    print("NPC0", (t.get("npcs") or [None])[0])
