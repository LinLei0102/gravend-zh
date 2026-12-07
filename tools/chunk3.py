import json, os
BASE = r"D:/自制产物/Gravend 汉化"
items = json.load(open(os.path.join(BASE,"data/jsx_missing2.json"), encoding="utf-8"))
work = os.path.join(BASE, "work3"); os.makedirs(work, exist_ok=True)
half = len(items) // 2
for i, part in enumerate([items[:half], items[half:]]):
    json.dump(part, open(os.path.join(work, "chunk_%02d.json" % i), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("CHUNKS", [len(items[:half]), len(items[half:])])
