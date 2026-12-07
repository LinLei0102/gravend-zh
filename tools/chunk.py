import os, json
BASE = r"D:/自制产物/Gravend 汉化"
todo = json.load(open(os.path.join(BASE,"data/todo.json"), encoding="utf-8"))
work = os.path.join(BASE, "work"); os.makedirs(work, exist_ok=True)
chunks = []; cur = []; chars = 0
for i, t in enumerate(todo):
    item = {"i": i, "p": t["path"], "k": t["key"], "en": t["en"]}
    cur.append(item); chars += len(t["en"])
    if chars >= 12000:
        chunks.append(cur); cur = []; chars = 0
if cur: chunks.append(cur)
for n, c in enumerate(chunks):
    json.dump(c, open(os.path.join(work, "chunk_%02d.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("CHUNKS", len(chunks), [len(c) for c in chunks], "TOTAL", len(todo))
print("CHARS", sum(len(t["en"]) for t in todo))
