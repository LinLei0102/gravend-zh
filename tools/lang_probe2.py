import re
p=r"D:/自制产物/Gravend 汉化/site-original/_raw/index-dyHaWIeK.js"
s=open(p,encoding="utf-8").read()
print("zhHans", len(re.findall("zhHans",s)))
for m in list(re.finditer("zhHans",s))[:6]:
    print("ZCTX>>>", s[max(0,m.start()-300):m.start()+300].replace(chr(10),"\\n"))
print("=====")
for kw in ["localStorage.setItem(\"language","language:","uiLanguage","translated YAML","translations"]:
    for m in list(re.finditer(re.escape(kw),s))[:3]:
        print("KW",kw,">>>", s[max(0,m.start()-200):m.start()+250].replace(chr(10),"\\n"))
