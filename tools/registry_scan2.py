# -*- coding: utf-8 -*-
import io, re, json, os
from collections import Counter
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pairs = {}
pat = re.compile(r'(["\x27]?)([a-zA-Z][a-zA-Z0-9_.]{4,90})\1\s*:\s*"((?:[^"\\]|\\.){2,800})"')
for m in pat.finditer(s):
    k, v = m.group(2), m.group(3)
    if "." not in k: continue
    if not re.search(r"[A-Za-z]{3,}", v): continue
    if re.search(r"[\u4e00-\u9fff]", v): continue
    pairs[k] = v
print("PAIRS", len(pairs))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
miss = {k: v for k, v in pairs.items() if v not in d}
vals = sorted(set(miss.values()))
print("MISSING_KEYS", len(miss), "UNIQUE", len(vals))
cnt = Counter(k.split(".")[0] for k in miss)
print("PREFIXES", cnt.most_common(12))
io.open(os.path.join(BASE, "data/audit/registry_missing.json"), "w", encoding="utf-8").write(json.dumps(miss, ensure_ascii=False, indent=1))
io.open(os.path.join(BASE, "data/audit/registry_values.json"), "w", encoding="utf-8").write(json.dumps(vals, ensure_ascii=False, indent=1))
