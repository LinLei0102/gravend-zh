p = r"D:/自制产物/Gravend 汉化/tools/patch.py"
s = open(p, encoding="utf-8").read()
bad = """    if replace_var_by_key_found(rel, body) if False else False:
        pass
"""
s = s.replace(bad, "")
open(p, "w", encoding="utf-8").write(s)
print("cleaned", "replace_var_by_key_found" in s)
