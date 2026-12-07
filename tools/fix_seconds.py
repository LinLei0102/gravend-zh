import os, yaml
BASE = r"D:/自制产物/Gravend 汉化"
P = os.path.join(BASE, "extracted/data/locales/zh-Hans/uiText/settings.yml")
d = yaml.safe_load(open(P, encoding="utf-8"))
d["settings"]["autosaveIntervalMs"]["seconds"] = "{seconds} 秒"
open(P, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100000))
print("OK")
