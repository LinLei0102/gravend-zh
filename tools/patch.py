import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
BT = chr(96); BS = chr(92); NL = chr(10)
SRC = os.path.join(BASE, "site-original/assets/index-dyHaWIeK.js")
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
OUT = os.path.join(BASE, "dist")

text = open(SRC, encoding="utf-8").read()
orig_len = len(text)

def esc(y):
    return y.replace(BS, BS + BS).replace(BT, BS + BT).replace("$" + "{", "$" + BS + "{")

zh_files = []
for root, dirs, files in os.walk(ZH):
    for f in files:
        if f.endswith(".yml"):
            rel = os.path.relpath(os.path.join(root, f), ZH).replace(os.sep, "/")
            zh_files.append((rel, open(os.path.join(root, f), encoding="utf-8").read()))
zh_map = dict(zh_files)
print("ZH_FILES", len(zh_files))

def replace_literal_at(pos):
    # pos points at the opening quote
    q = text[pos]
    k = pos + 1
    n = len(text)
    while k < n:
        c = text[k]
        if c == BS: k += 2; continue
        if c == q: break
        k += 1
    return pos, k

def patch_rel(rel, body):
    global text
    pat = re.compile('"([^"]*locales/zh-Hans/' + re.escape(rel) + ')":')
    hits = 0
    # 从后往前替换，避免偏移失效
    for m in reversed(list(pat.finditer(text))):
        p = m.end()
        while p < len(text) and text[p] in " \t" + NL:
            p += 1
        if p >= len(text) or text[p] not in {'"', "'", BT}:
            continue          # 值是指针变量，交给 var 替换
        start, end = replace_literal_at(p)
        text = text[:start] + text[p] + esc(body) + text[p] + text[end + 1:]
        hits += 1
    return hits

def replace_var(key, body):
    global text
    m = re.search('"' + re.escape(key) + '":([A-Za-z_$][A-Za-z0-9_$]*)', text)
    if not m:
        return False
    var = m.group(1)
    pat = "(?<![A-Za-z0-9_$])" + re.escape(var) + "[ ]*=[ ]*"
    for mm in re.finditer(pat, text):
        qp = mm.end()
        if qp >= len(text): break
        q = text[qp]
        if q not in {'"', "'", BT}: continue
        k = qp + 1
        while k < len(text):
            c = text[k]
            if c == BS: k += 2; continue
            if c == q: break
            k += 1
        text = text[:qp] + q + esc(body) + q + text[k+1:]
        return True
    return False

inline = 0; viaref = 0; missing = []
for rel, body in zh_files:
    n = patch_rel(rel, body)
    if n:
        inline += n
        continue
    # 变量指针形式
    got = False
    m = re.search('"([^"]*locales/zh-Hans/' + re.escape(rel) + ')":([A-Za-z_$][A-Za-z0-9_$]*)', text)
    if m and replace_var(m.group(1), body):
        viaref += 1; got = True
    if not got:
        missing.append(rel)
print("INLINE_REPLACED", inline, "VAR_REPLACED", viaref, "MISSING", len(missing))

inject_ok = 0
for rel in missing:
    body = zh_map[rel]
    cat = rel.split("/")[0]
    anchor = "locales/zh-Hans/" + cat + "/"
    idx = text.find(anchor)
    if idx < 0:
        anchor = "locales/zh-Hans/" + rel
        idx = text.find(anchor)
    if idx < 0:
        print("CANNOT_ANCHOR", rel); continue
    q = text.rfind('"', 0, idx)
    prefix = text[q+1:idx]
    mstart = text.rfind("Object.assign({", 0, q)
    if mstart < 0:
        print("CANNOT_MAP", rel); continue
    ins = mstart + len("Object.assign({")
    entry = '"' + prefix + "locales/zh-Hans/" + rel + '":' + BT + esc(body) + BT + ","
    text = text[:ins] + entry + text[ins:]
    inject_ok += 1
print("INJECTED", inject_ok)

# --- UI: 解除语言按钮的 devMode 门 ---
UI_PATCHES = [
    ('e&&s.jsx(ae,{variant:"secondary",size:"xs",onClick:c,title:n.language.title',
     '!0&&s.jsx(ae,{variant:"secondary",size:"xs",onClick:c,title:n.language.title', 1),
    ('e&&s.jsx("div",{className:"mt-2 flex justify-center",children:s.jsx(ae,{variant:"secondary",size:"sm",onClick:l,title:n.language.title',
     '!0&&s.jsx("div",{className:"mt-2 flex justify-center",children:s.jsx(ae,{variant:"secondary",size:"sm",onClick:l,title:n.language.title', 1),
]
for old, new, expect in UI_PATCHES:
    got = text.count(old)
    if got == expect: text = text.replace(old, new)
    print("UI_PATCH", got, "of", expect, "ok" if got == expect else "MISMATCH")

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
open(os.path.join(OUT, "assets/index-dyHaWIeK.js"), "w", encoding="utf-8", newline="").write(text)
print("BYTES", orig_len, "->", len(text))
