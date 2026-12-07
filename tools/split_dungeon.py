import json, os
BASE = r"D:/自制产物/Gravend 汉化"
lines = json.load(open(os.path.join(BASE,"data/dungeon_lines.json"), encoding="utf-8"))
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
left = [(i, v) for i, v in enumerate(lines) if v not in d]
print("LEFT", len(left))
outdir = os.path.join(BASE, "data/dungeon")
os.makedirs(outdir, exist_ok=True)
N = 8
size = (len(left) + N - 1) // N
for k in range(N):
    part = left[k*size:(k+1)*size]
    if not part: continue
    json.dump([{"i": i, "en": v} for i, v in part],
              open(os.path.join(outdir, f"chunk_{k}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    print("chunk", k, len(part), "range", part[0][0], part[-1][0])
