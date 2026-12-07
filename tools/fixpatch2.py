p = r"D:/自制产物/Gravend 汉化/tools/patch.py"
s = open(p, encoding="utf-8").read()
key = 'prefix + anchor + rel'
alt = 'prefix + "locales/zh-Hans/" + rel'
assert key in s, "anchor pattern missing"
s = s.replace(key, alt)
open(p, "w", encoding="utf-8").write(s)
print("FIXED", alt in s)
