p = r"D:/自制产物/Gravend 汉化/tools/regen_dompatch.py"
s = open(p, encoding="utf-8").read()
old = '''    if not names: continue'''
if old in s:
    s = s.replace(old, '''    if not names: continue
    lit = re.sub(r"\\{[A-Za-z0-9_]+\\}", "", en).strip()
    if len(lit) <= 1: continue''')
    open(p, "w", encoding="utf-8").write(s)
    print("REGEN_PATCHED")
else:
    print("MISS")
