import json, re, os, collections
BASE = r"D:/自制产物/Gravend 汉化"
rows = json.load(open(os.path.join(BASE, "data/ui_yml_english.json"), encoding="utf-8"))
KW = re.compile(r"(^keywords\[|.keywords$)")
def sentence(v):
    if " " not in v.strip(): return False
    if re.fullmatch(r"[A-Za-z0-9_./:+-]+(\s[A-Za-z0-9_./:+-]+)*", v.strip()) and "." not in v and "!" not in v and "?" not in v and len(v.split()) <= 3:
        pass
    return True
keep = []
for r in rows:
    p = r["path"]
    if KW.search(p): continue
    if "hollowConversations" in r["file"]: continue
    v = r["en"]
    if not re.search(r"[A-Za-z]{2,}", v): continue
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", v): continue      # 标识符
    if re.fullmatch(r"\{[^}]+\}", v.strip()): continue           # 纯占位符
    if " " not in v and len(v) < 12: continue                      # 短单字（HUD 等交给 DOM）
    keep.append(r)
print("KEEP", len(keep), dict(collections.Counter(k["file"] for k in keep)))
json.dump(keep, open(os.path.join(BASE, "data/ui_yml_keep.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for k in keep[:20]: print(k["file"], "|", k["path"], "|", k["en"][:80])
