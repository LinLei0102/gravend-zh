# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
pat = re.compile(r"[\u4e00-\u9fff][：:]\s*[A-Za-z][A-Za-z ]{2,}")
hits = [(k, v) for k, v in d.items() if isinstance(v, str) and pat.search(v)]
print("MIXED_LINES", len(hits))
seen = {}
for k, v in hits:
    m = pat.search(v)
    tail = v[m.end()-0:][:0]
    frag = re.search(r"[\u4e00-\u9fff][：:]\s*([A-Za-z][A-Za-z0-9 ']{2,})", v)
    if frag:
        seen.setdefault(frag.group(1)[:20], 0)
        seen[frag.group(1)[:20]] += 1
for f, c in sorted(seen.items(), key=lambda x: -x[1])[:20]:
    print("  ", repr(f), c)
