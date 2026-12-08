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
# 状态名：status 上下文 250 字符内的 name
status_names = set()
for m in re.finditer(r"status", s, re.I):
    seg = s[m.start():m.start()+260]
    for n in re.finditer(r'name:"((?:[^"\\\\]|\\\\.){3,40})"', seg):
        v = eng(n.group(1))
        if v and v not in known: status_names.add(v)
# 含数值/公式的描述
formulas = set()
for m in re.finditer(r'description:"((?:[^"\\\\]|\\\\.){6,600})"', s):
    v = m.group(1)
    e = eng(v)
    if not e or e in known: continue
    if re.search(r"(\d|%|×|STR|AGI|MAG|DEF|MDEF|STA|EVA|HP|MP)", e):
        formulas.add(e)
print("STATUS_NAMES", len(status_names))
print("FORMULA_DESCS", len(formulas))
json.dump(sorted(status_names), io.open(os.path.join(BASE, "data/audit/status_names.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sorted(formulas), io.open(os.path.join(BASE, "data/audit/formula_descs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in sorted(status_names)[:10]: print("  S:", x)
for x in sorted(formulas)[:5]: print("  F:", x[:110])
