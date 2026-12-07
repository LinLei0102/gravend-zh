p = r"D:/自制产物/Gravend 汉化/tools/regen_dompatch.py"
s = open(p, encoding="utf-8").read()
if "numeric" in s: print("ALREADY")
old = """    pat = "^"; idx = 0
    for m in re.finditer(r"\\{([A-Za-z0-9_]+)\\}", en):
        pat += re.escape(en[idx:m.start()]) + "(.+?)"; idx = m.end()
    pat += re.escape(en[idx:]) + "$""""
new = """    pat = "^"; idx = 0
    for m in re.finditer(r"\\{([A-Za-z0-9_]+)\\}", en):
        tail = en[m.end():m.end()+2]
        cap = r"(\\d+(?:[.,]\\d+)?)" if re.match(r"[mshd](?![A-Za-z])", tail) else "(.+?)"
        pat += re.escape(en[idx:m.start()]) + cap; idx = m.end()
    pat += re.escape(en[idx:]) + "$""""
assert old in s, "pattern not found"
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("REGEN_NUMERIC_OK")