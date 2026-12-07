# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
old = '    if (mode === "native") { try { window.localStorage.setItem(KEY, "zh-Hans"); } catch (e) {} }'
new = '''    var NO_LOCALE = false;
    try { NO_LOCALE = window.localStorage.getItem("zh.k.locale") === "1"; } catch (e) {}
    if (mode === "native" && !NO_LOCALE) { try { window.localStorage.setItem(KEY, "zh-Hans"); } catch (e) {} }'''
assert old in s
s = s.replace(old, new, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("LOCALE_KNOB", "NO_LOCALE" in s)
