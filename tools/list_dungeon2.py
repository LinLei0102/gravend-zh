import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dungeon_lines.json"), encoding="utf-8"))
for i in range(87, 200):
    tag = "OK" if lines[i] in d else "  "
    print(tag, i, "|", lines[i][:150])
