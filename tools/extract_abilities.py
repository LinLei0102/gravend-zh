import re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pairs = re.findall(r'name:"([^"]{2,60})",description:"([^"]{2,400})"', s)
print("PAIRS", len(pairs))
names = {n for n, d in pairs}
descs = {d for n, d in pairs}
# 额外标签
extra = ["MAG","STA","AGI","Show sources","Tiles Visited","Tiles Cleansed","Played",
         "Auto-cast: Off","Auto-cast: On","Spells available for {job}",
         "Spell damage bypasses enemy {x}.","From Scribing","Bought in Spore",
         "Made with a Wizard ability","Owned:","Fuel:"]
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
small = {
 "MAG": "魔力", "STA": "耐力", "AGI": "敏捷", "Show sources": "显示来源",
 "Tiles Visited": "已探索地块", "Tiles Cleansed": "已净化地块", "Played": "游戏时长",
 "Auto-cast: Off": "自动施法：关", "Auto-cast: On": "自动施法：开",
 "Spells available for {job}": "{job}可用的法术",
 "Spell damage bypasses enemy {x}.": "法术伤害无视敌方的{x}。",
 "From Scribing": "由抄写获得", "Bought in Spore": "在孢子镇购买",
 "Made with a Wizard ability": "由巫师能力制作", "Owned:": "已拥有：", "Fuel:": "燃料：",
}
for k, v in small.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
# 导出待译
items = sorted({x for x in (names | descs) if re.search(r"[A-Za-z]{2,}", x)})
print("ABIL_STRINGS", len(items), "CHARS", sum(len(x) for x in items))
work = os.path.join(BASE, "work4"); os.makedirs(work, exist_ok=True)
size, cur, idx = 0, [], 0
chunks = []
for t in items:
    cur.append(t); size += len(t)
    if size >= 9000: chunks.append(cur); cur = []; size = 0
if cur: chunks.append(cur)
for i, c in enumerate(chunks):
    json.dump(c, open(os.path.join(work, "chunk_%02d.json" % i), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("CHUNKS", len(chunks), [len(c) for c in chunks])
