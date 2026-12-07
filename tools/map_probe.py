import re, json, os, collections
p=r"D:/自制产物/Gravend 汉化/site-original/_raw/index-dyHaWIeK.js"
s=open(p,encoding="utf-8").read()
pairs = re.findall(r'"([^"]*(?:src/data|\.\./\.\./data)[^"]*\.yml)":([A-Za-z_$][A-Za-z0-9_$]*)', s)
print("PAIRS", len(pairs))
print("SAMPLE", pairs[:3])
paths = collections.Counter(pth for pth,_ in pairs)
dup = [k for k,v in paths.items() if v>1]
print("DUP_PATHS", len(dup), dup[:3])
en = [p for p,_ in pairs if "locales/zh-Hans" not in p]
zh = [p for p,_ in pairs if "locales/zh-Hans" in p]
print("EN", len(en), "ZH", len(zh))
en_set = set(os.path.basename(p) for p in en)
zh_set = set(os.path.basename(p) for p in zh)
print("EN_ONLY", len(en_set-zh_set), "ZH_ONLY", len(zh_set-en_set))
print("missing_sample", sorted(en_set-zh_set)[:25])
vars_ = set(v for _,v in pairs)
print("VARS", len(vars_))
