import re
BASE = r"D:/自制产物/Gravend 汉化"
text = open(BASE + "/site-original/assets/index-dyHaWIeK.js", encoding="utf-8").read()
rel = "uiText/settings.yml"
pat = re.compile('"([^"]*locales/zh-Hans/' + re.escape(rel) + ')":')
print("MATCHES", len(pat.findall(text)))
i = text.find("locales/zh-Hans/uiText/settings.yml")
print("IDX", i, repr(text[i-40:i+60]))
print("AFTER_COLON", repr(text[i+len("locales/zh-Hans/uiText/settings.yml")+1:i+len("locales/zh-Hans/uiText/settings.yml")+12]))
