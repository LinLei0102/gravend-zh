import re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
start = s.find("const bse={")
seg = s[start:start+3000]
pairs = dict(re.findall(r'([A-Za-z]+):"([^"]{10,600})"', seg))
print("KEYS", list(pairs))
# eva/meva 是数组拼接，单独抓
for m in re.finditer(r'(eva|meva):\[([^\]]+)\]\.join\(" "\)', seg):
    parts = re.findall(r'"([^"]*)"', m.group(2))
    pairs[m.group(1)] = " ".join(parts)
print("COUNT", len(pairs))
json.dump(pairs, open(os.path.join(BASE,"data/stat_tooltips.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
for k, v in pairs.items(): print(k, "|", v[:90])
