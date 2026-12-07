import os
p = r"D:/自制产物/Gravend 汉化/tools/patch.py"
s = open(p, encoding="utf-8").read()
marker = 'os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)'
block = '''# --- UI: 解除语言按钮的 devMode 门（作者把切换入口藏在了 devMode 里）---
UI_PATCHES = [
    ('e&&s.jsx(ae,{variant:"secondary",size:"xs",onClick:c,title:n.language.title',
     '!0&&s.jsx(ae,{variant:"secondary",size:"xs",onClick:c,title:n.language.title', 1),
    ('e&&s.jsx("div",{className:"mt-2 flex justify-center",children:s.jsx(ae,{variant:"secondary",size:"sm",onClick:l,title:n.language.title',
     '!0&&s.jsx("div",{className:"mt-2 flex justify-center",children:s.jsx(ae,{variant:"secondary",size:"sm",onClick:l,title:n.language.title', 1),
]
for old, new, expect in UI_PATCHES:
    got = text.count(old)
    if got == expect:
        text = text.replace(old, new)
    print("UI_PATCH", got, "of", expect, "ok" if got == expect else "MISMATCH")

'''
assert marker in s
s = s.replace(marker, block + marker)
open(p, "w", encoding="utf-8").write(s)
print("PATCH_SCRIPT_UPDATED")
