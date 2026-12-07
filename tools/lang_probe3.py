import re
p=r"D:/自制产物/Gravend 汉化/site-original/_raw/index-dyHaWIeK.js"
s=open(p,encoding="utf-8").read()
pats = ["location.reload", "zh-hans", "zhHansText", "translatedYaml", "localizedYaml", "getLanguage", "setLanguage", "yamlZh", "_zh", "applyTranslat"]
for kw in pats:
    ms=list(re.finditer(re.escape(kw),s))
    print("###",kw,len(ms))
    for m in ms[:2]:
        print("  ", s[max(0,m.start()-260):m.start()+260].replace(chr(10),"\\n")[:560])
