# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
known = set(d)
names = set(); texts = set()
for m in re.finditer(r'family:"([a-zA-Z]+)"', s):
    seg = s[max(0, m.start()-700):m.start()+700]
    nm = re.search(r'name:"((?:[^"\\]|\\.){2,60})"', seg)
    if nm:
        v = nm.group(1)
        if re.search(r"[A-Za-z]{2,}", v) and not re.search(r"[\u4e00-\u9fff]", v) and v not in known:
            names.add(v)
    tx = re.search(r'(?:text|description|effect):"((?:[^"\\]|\\.){5,300})"', seg)
    if tx:
        v = tx.group(1)
        if re.search(r"[A-Za-z]{3,}", v) and not re.search(r"[\u4e00-\u9fff]", v) and v not in known:
            texts.add(v)
print("CARD_NAMES_MISSING", len(names))
print("CARD_TEXTS_MISSING", len(texts))
json.dump(sorted(names | texts), io.open(os.path.join(BASE, "data/audit/card_entities.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in sorted(names)[:8]: print("  N:", x)
for x in sorted(texts)[:5]: print("  T:", x[:90])
