import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
rows = []
for m in re.finditer(r'type:"(main|side)",visible:', s):
    st = max(0, m.start()-400)
    win = s[st:m.start()+2500]
    tid = re.search(r'id:"([A-Za-z0-9_]+)",title:"((?:[^"\\]|\\.)*)"', win)
    seg = s[m.start():m.start()+1500]
    desc = re.search(r'description:"((?:[^"\\]|\\.)*)"', seg)
    rew = re.search(r'rewards:"((?:[^"\\]|\\.)*)"', seg)
    labels = re.findall(r'label:"((?:[^"\\]|\\.)*)"', seg)
    hints = re.findall(r'hint:"((?:[^"\\]|\\.)*)"', seg)
    rows.append({
        "id": tid.group(1) if tid else "",
        "title": tid.group(2) if tid else "",
        "type": m.group(1),
        "desc": desc.group(1) if desc else "",
        "rewards": rew.group(1) if rew else "",
        "labels": labels[:4],
        "hints": hints[:4],
    })
seen, uniq = set(), []
for r in rows:
    k = r["id"] + "|" + r["title"]
    if k in seen: continue
    seen.add(k); uniq.append(r)
print("TOTAL", len(uniq))
for r in uniq:
    print("-", r["id"], "|", r["title"], "|", r["type"], "|", r["desc"][:50])
json.dump(uniq, open(os.path.join(BASE,"data/quests.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
