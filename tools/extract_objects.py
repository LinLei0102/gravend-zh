import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
objpat = re.compile(r'\{id:"([A-Za-z0-9_]+)",name:"((?:[^"\\]|\\.)*)"')
enemies, items, others = [], [], []
seen = set()
for m in objpat.finditer(s):
    oid, nm = m.group(1), m.group(2)
    if oid in seen: continue
    seen.add(oid)
    win = s[m.start():m.start()+1200]
    desc = re.search(r'description:"((?:[^"\\]|\\.)*)"', win)
    desc = desc.group(1) if desc else ""
    if "maxHP:" in win[:600]:
        enemies.append({"id": oid, "name": nm, "desc": desc})
    elif re.search(r'\bslot:"', s[max(0,m.start()-300):m.start()+300]) or "baseValue" in win[:400]:
        items.append({"id": oid, "name": nm, "desc": desc})
    else:
        others.append({"id": oid, "name": nm, "desc": desc})
print("ENEMIES", len(enemies), "ITEMS", len(items), "OTHERS", len(others))
missE = [e for e in enemies if e["name"] not in d]
print("ENEMY_MISSING", len(missE))
for e in missE[:20]: print("  ", e["id"], "|", e["name"])
json.dump({"enemies": enemies, "items": items, "others": others}, open(os.path.join(BASE,"data/objects.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
