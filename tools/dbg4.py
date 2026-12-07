import os, yaml, glob
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE,"extracted/data"); ZH = os.path.join(EN,"locales/zh-Hans")
for rel in ["uiText/menu.yml","uiText/controls.yml","uiText/header.yml"]:
    e = os.path.join(EN, rel.replace("/",os.sep)); z = os.path.join(ZH, rel.replace("/",os.sep))
    print(rel, "EN", os.path.exists(e), "ZH", os.path.exists(z))
    if os.path.exists(z):
        d = yaml.safe_load(open(z,encoding="utf-8")) or {}
        print("   zh keys", list(d)[:8], "| settings =", repr(d.get("settings")))
print("UI_FILES", sorted(os.path.basename(p) for p in glob.glob(os.path.join(EN,"uiText","*.yml"))))
print("ZH_UI_FILES", sorted(os.path.basename(p) for p in glob.glob(os.path.join(ZH,"uiText","*.yml"))))
