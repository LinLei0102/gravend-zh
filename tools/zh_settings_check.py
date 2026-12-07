import os, yaml, re
BASE = r"D:/自制产物/Gravend 汉化"
ZH = os.path.join(BASE,"extracted/data/locales/zh-Hans/uiText/settings.yml")
d = yaml.safe_load(open(ZH, encoding="utf-8"))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, p+"."+k if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, p+"[%d]"%i)
    else:
        if isinstance(o, str) and ("scale" in p.lower() or "dimmer" in p.lower() or "sidebar" in p.lower()):
            print(p, "=", repr(o)[:80])
walk(d)
print("---- bundle check")
b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
for probe in ["游戏内容缩放", "Gameplay content scale", "侧栏缩放", "应用侧栏缩放"]:
    print(probe, b.count(probe))
