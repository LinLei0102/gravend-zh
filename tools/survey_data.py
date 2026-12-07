import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r'\b(name|title|description|passiveDescription|passive|label|hint|flavor|effect|logTemplate|rewardText):"((?:[^"\\]|\\.){3,400})"')
cands = {}
for m in pat.finditer(s):
    field, val = m.group(1), m.group(2)
    if val in cands: continue
    if not re.search(r'[A-Za-z]{3,}', val): continue
    if re.search(r'[\u4e00-\u9fff]', val): continue          # 已含中文
    if val.startswith(("http", "/", "#", ".")): continue
    if val in d: continue
    cands[val] = field
print("MISSING_TOTAL", len(cands))
from collections import Counter
print(Counter(cands.values()).most_common())
json.dump(list(cands.keys()), open(os.path.join(BASE,"data/data_strings.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
