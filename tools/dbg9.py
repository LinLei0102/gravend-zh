import json, os, glob, re
BASE = r"D:/自制产物/Gravend 汉化"
todo = json.load(open(os.path.join(BASE,"data/todo.json"), encoding="utf-8"))
tr = {}
for fp in sorted(glob.glob(os.path.join(BASE,"work/tr_*.json"))):
    for k, v in json.load(open(fp, encoding="utf-8")).items(): tr[int(k)] = v
target = "You gave the charged capacitor to Amie."
hits = [(i, t) for i, t in enumerate(todo) if target in t["en"]]
print("TODO_HITS", len(hits))
for i, t in hits[:2]:
    print(" i", i, "en", repr(t["en"][:80]), "zh", repr(tr.get(i, "<none>")[:60]))
print("IN_TR", len(tr), "TODO", len(todo))
# check dict
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
print("DICT_HAS_PREFIX", any(k.startswith(target) for k in d))
