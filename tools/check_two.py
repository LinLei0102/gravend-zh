import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dungeon_lines.json"), encoding="utf-8"))
for probe in ["You can feel it now: the world has rules besides hunger.",
              "The air tightens. Your footsteps sound like confessions. It does not hunt you. It remembers you."]:
    print("IN_DICT", probe[:40], probe in d)
    hits = [ (i, v[:60]) for i, v in enumerate(lines) if v.startswith(probe[:30]) ]
    print("   lines:", hits[:3])
