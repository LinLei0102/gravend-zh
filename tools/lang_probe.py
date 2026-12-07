import re, json
p=r"D:/自制产物/Gravend 汉化/site-original/_raw/index-dyHaWIeK.js"
s=open(p,encoding="utf-8").read()
cjk=re.findall(r"[\u4e00-\u9fff]",s)
print("CJK_CHARS",len(cjk))
idx=[m.start() for m in re.finditer(r"[\u4e00-\u9fff]",s)]
print("CJK_SPAN", idx[0] if idx else -1, idx[-1] if idx else -1)
for kw in ["language","Language","zh","chinese","Chinese","locale","LanguageSelect","lang"]:
    print("kw",kw,len(re.findall(re.escape(kw),s)))
for m in list(re.finditer(r"Language",s))[:8]:
    print("CTX", s[max(0,m.start()-160):m.start()+200].replace(chr(10)," "))
