import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
CJK = re.compile(r"[\u4e00-\u9fff]")
added_lines = 0
for en in list(d):
    if chr(10) not in en: continue
    zh = d[en]
    el = en.split(chr(10)); zl = zh.split(chr(10))
    if len(el) != len(zl): continue
    for a, b in zip(el, zl):
        a = a.strip(); b = b.strip()
        if len(a) >= 6 and b and re.search(r"[A-Za-z]{3,}", a) and a not in d:
            d[a] = b; added_lines += 1
extra = {
 "Encounter Chance: {p}%": "遭遇概率：{p}%",
 "Coords: {v}": "坐标：{v}",
 "You were defeated by {n}.": "你被{n}击败了。",
 "New side quest unlocked: {n}": "解锁新支线任务：{n}",
 "New gear acquired: {n}.": "获得新装备：{n}。",
 "New gear acquired: {n}": "获得新装备：{n}",
 "You have died.": "你已死亡。",
 "You awaken at the Nevergrave.": "你在永墓醒来。",
 "You keep all gear, memories": "你保留所有装备、记忆",
 "(XP), and abilities.": "（经验值）与能力。",
 "Cleanse {n}": "净化 {n}",
}
for k, v in extra.items(): d[k] = v
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("LINE_ADDED", added_lines, "TOTAL", len(d))
