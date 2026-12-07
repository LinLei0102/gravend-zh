import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\b(name|title|description|passiveDescription|passive|label|hint|flavor|effect|logTemplate|rewardText):"((?:[^"\\]|\\.){3,400})"')
from collections import Counter
c = Counter(); miss = []
seen = set()
for m in pat.finditer(s):
    f, v = m.group(1), m.group(2)
    if v in d or v in seen: continue
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if not re.search(r'[A-Za-z]{3,}', v): continue
    if v.startswith(("http","/","#",".")): continue
    seen.add(v); miss.append((f, v)); c[f]+=1
print("REMAINING", len(miss), c.most_common())
for f, v in miss[:30]:
    print(f, "|", v[:100])
