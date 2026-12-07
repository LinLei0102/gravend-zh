import os, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
for f in ["uiText/modals/catchupHub.yml"]:
    p = os.path.join(BASE, "extracted/data", f.replace("/", os.sep))
    z = os.path.join(BASE, "extracted/data/locales/zh-Hans", f.replace("/", os.sep))
    print("EN", os.path.exists(p), "ZH", os.path.exists(z))
    for path in (p, z):
        if not os.path.exists(path): continue
        d = yaml.safe_load(open(path, encoding="utf-8"))
        print(path.split("data")[-1], list(d)[:8])
        txt = json.dumps(d, ensure_ascii=False)
        print("  has deathCheck:", "deathCheck" in txt)
        print("  sample:", txt[:400])
