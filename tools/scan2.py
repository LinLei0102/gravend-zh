# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r"D:/自制产物/Gravend 汉化"
s = io.open(BASE + "/dist/assets/index-dyHaWIeK.js", encoding="utf-8").read()
d = json.load(io.open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
known = set(d)
def eng(v):
    v = v.strip()
    if len(v) < 3: return None
    if re.search(r"[\u4e00-\u9fff]", v): return None
    if not re.search(r"[A-Za-z]{2,}", v): return None
    return v
status = set()
for m in re.finditer(r'label:"((?:[^"\\]|\\.){3,60})",description:"((?:[^"\\]|\\.){6,400})"', s):
    lab, desc = m.group(1), m.group(2)
    tail = s[m.end():m.end()+400]
    if "isPositive" not in tail and "duration" not in tail: continue
    for v in (lab, desc):
        e = eng(v)
        if e and e not in known: status.add(e)
formula = set()
for m in re.finditer(r'description:"((?:[^"\\]|\\.){6,500})"', s):
    e = eng(m.group(1))
    if not e or e in known: continue
    if re.search(r"\d\s*%|\d+\s*[x×]|\b(STR|AGI|MAG|DEF|MDEF|STA|EVA|HP|MP)\b", e): formula.add(e)
print("STATUS_MISSING", len(status))
print("FORMULA_MISSING", len(formula))
json.dump(sorted(status), io.open(os.path.join(BASE, "data/audit/status_gaps.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sorted(formula), io.open(os.path.join(BASE, "data/audit/formula_gaps.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in sorted(status)[:8]: print("  S:", x[:80])
for x in sorted(formula)[:6]: print("  F:", x[:100])
