import re
p=r"D:/自制产物/Gravend 汉化/site-original/_raw/index-dyHaWIeK.js"
s=open(p,encoding="utf-8").read()
ms=list(re.finditer("zh-Hans",s))
print("COUNT",len(ms))
for i,m in enumerate(ms[:14]):
    print("---",i, s[max(0,m.start()-350):m.start()+250].replace(chr(10),"\\n"))
