import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
hits = []
for k, v in d.items():
    if "{" in k and ("m" in k or "s" in k):
        names = re.findall(r"\{([A-Za-z0-9_]+)\}", k)
        if not names: continue
        lit = re.sub(r"\{[A-Za-z0-9_]+\}", "", k)
        if re.search(r"(^|[^A-Za-z])m([^A-Za-z]|$)|(^|[^A-Za-z])s([^A-Za-z]|$)", lit):
            hits.append((k, v))
print("HITS", len(hits))
for k, v in hits[:20]: print(repr(k), "->", repr(v))
