import re
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
for pat in [r'"\.\./data/locales/zh-Hans/uiText/settings[.]yml"', r'"\.\./\.\./data/locales/zh-Hans/uiText/settings[.]yml"', r'"src/data/locales/zh-Hans/uiText/settings[.]yml"', r'"\.\./data/uiText/settings[.]yml"', r'"src/data/uiText/settings[.]yml"']:
    print(pat, len(re.findall(pat, s)))
print("--- loader calls (any zh path in Fkt-like call)")
for m in list(re.finditer(r'\(([A-Za-z_$][\w$]*),\s*"(src/data/locales/zh-Hans/uiText/[^"]+)"\)', s))[:8]:
    print("  ", m.group(1), m.group(2))
print("--- map containing settings zh key")
i = s.find('"src/data/locales/zh-Hans/uiText/settings.yml"')
print(s[max(0,i-260):i+60].replace(chr(10)," | "))
