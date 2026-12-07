import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
exact = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(BASE,"data/dom_lines.json"), encoding="utf-8"))
for k, v in lines.items(): exact.setdefault(k, v)
tpl = {}
for en in list(exact):
    zh = exact[en]
    names = re.findall(r"\{([A-Za-z0-9_]+)\}", en)
    if not names: continue
    lit = re.sub(r"\{[A-Za-z0-9_]+\}", "", en).strip()
    if len(lit) <= 1: continue
    pat = "^"; idx = 0
    for m in re.finditer(r"\{([A-Za-z0-9_]+)\}", en):
        tail = en[m.end():m.end() + 2]
        prev_ch = en[m.start() - 1] if m.start() > 0 else ""
        next_ch = en[m.end()] if m.end() < len(en) else ""
        bounded = (not prev_ch.isalnum()) and (next_ch == "" or not next_ch.isalnum())
        if re.match(r"[mshd](?![A-Za-z])", tail):
            cap = r"(\d+(?:[.,]\d+)?)"
        elif bounded and en[m.end():].strip() in ("", ".", "!", "?", "…"):
            cap = r"(.+?)"           # 句尾/句末标点前的占位符：允许物品名等多词
        elif bounded:
            cap = r"(\S+)"          # 前后都是标点/边界时，只吃一个词，避免吞掉整行
        else:
            cap = "(.+?)"
        pat += re.escape(en[idx:m.start()]) + cap; idx = m.end()
    pat += re.escape(en[idx:]) + "$"
    tpl[pat] = {"names": names, "zh": zh}
    del exact[en]
t = open(os.path.join(BASE,"tools/dom_patch_template.js"), encoding="utf-8").read()
out = t.replace("__EXACT__", json.dumps(exact, ensure_ascii=False)).replace(
      "__TEMPLATES__", json.dumps([[k, v["names"], v["zh"]] for k, v in sorted(tpl.items(), key=lambda kv: -len(kv[0]))], ensure_ascii=False))
p = os.path.join(BASE,"dist/assets/zh-dialogue-patch.js")
open(p, "w", encoding="utf-8", newline="").write(out)
print("EXACT", len(exact), "TPL", len(tpl), "BYTES", len(out))
