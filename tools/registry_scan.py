# -*- coding: utf-8 -*-
import io, re, json, os
from collections import Counter
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
pairs = {}
for m in re.finditer(r'"([a-zA-Z][a-zA-Z0-9_.]{6,80})"\s*:\s*"((?:[^"\\]|\\.){2,600})"', s):
    k, v = m.group(1), m.group(2)
    if "." not in k: continue
    if not re.search(r"[A-Za-z]{3,}", v): continue
    if re.search(r"[\u4e00-\u9fff]", v): continue
    pairs[k] = v
print("PAIRS", len(pairs))
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
miss = {k: v for k, v in pairs.items() if v not in d}
print("MISSING", len(miss))
cnt = Counter(k.split(".")[0] for k in miss)
print("PREFIXES", cnt.most_common(15))
io.open(os.path.join(BASE, "data/audit/registry_missing.json"), "w", encoding="utf-8").write(json.dumps(miss, ensure_ascii=False, indent=1))
vals = sorted(set(miss.values()))
print("UNIQUE_VALUES", len(vals))
io.open(os.path.join(BASE, "data/audit/registry_values.json"), "w", encoding="utf-8").write(json.dumps(vals, ensure_ascii=False, indent=1))
for v in vals[:8]: print("  -", v[:90])
