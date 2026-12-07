import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Your current job cannot gather here.": "你当前的职业无法在此采集。",
 "Your current job cannot gather here": "你当前的职业无法在此采集",
 "Gathering available for: {x}": "可采集职业：{x}",
 "Gathering available for:": "可采集职业：",
 "You can only change jobs at a Temple.": "你只能在神殿中更换职业。",
 "Angler": "垂钓者",
})
# 统一「钓客」→「垂钓者」
n = 0
for k, v in list(d.items()):
    if isinstance(v, str) and "钓客" in v:
        d[k] = v.replace("钓客", "垂钓者"); n += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("HARMONIZED", n, "TOTAL", len(d))
