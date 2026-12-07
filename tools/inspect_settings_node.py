import os, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "extracted/data/locales/zh-Hans/uiText/settings.yml")
d = yaml.safe_load(open(p, encoding="utf-8"))
s = d.get("settings", {})
print("TOTAL_SETTINGS_KEYS", len(s))
node = s.get("applySaveSettingsToAll")
print(json.dumps(node, ensure_ascii=False, indent=1)[:1200])
print("--- other english keys")
for k, v in s.items():
    if isinstance(v, dict):
        for kk, vv in v.items():
            if isinstance(vv, str) and not any('\u4e00' <= c <= '\u9fff' for c in vv):
                print("  ", k, ".", kk, "=", repr(vv)[:70])
