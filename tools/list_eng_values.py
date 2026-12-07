import json, os
BASE = r"D:/自制产物/Gravend 汉化"
rows = json.load(open(os.path.join(BASE,"data/zh_english_values.json"), encoding="utf-8"))
for i, r in enumerate(rows):
    print(i, "|", r["path"], "|", r["key"], "|", repr(r["zh"])[:80])
