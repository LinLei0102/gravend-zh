import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "(Offline catchup) Suppressed {n} combat log lines.": "（离线补算）已省略 {n} 条战斗日志。",
 "(Offline catchup)": "（离线补算）",
 "TALK TO {x}": "对话：{x}", "Talk to {x}": "对话：{x}",
 "Visit {x}": "前往 {x}",
 "OWNED": "已拥有", "UNOWNED": "未拥有", "Owned": "已拥有", "Unowned": "未拥有",
 "Buy Remaining ({n})": "购买剩余（{n}）",
 "You must be a {x} to use the kitchen. Change your {y} at a {z}.": "需要是{x}才能使用厨房。请在{z}更换你的{y}。",
 "Dividend: {n} 金币 / sec": "分红：{n} 金币 / 秒",
 "Dividend:": "分红：",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
