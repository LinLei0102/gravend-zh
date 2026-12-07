import os, yaml
BASE = r"D:/自制产物/Gravend 汉化"
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans/uiText")
for f in ["settings.yml", "controls.yml", "gameMenu.yml", "gearScreen.yml", "settingsTools.yml"]:
    p = os.path.join(ZH, f)
    if not os.path.exists(p): print("MISS", f); continue
    d = yaml.safe_load(open(p, encoding="utf-8"))
    def walk(o, path=""):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, path + "." + k if path else k)
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, path + "[%d]" % i)
        elif isinstance(o, str) and len(o) > 25 and not any('\u4e00' <= c <= '\u9fff' for c in o):
            print(f, "|", path, "|", o[:160])
    walk(d)
