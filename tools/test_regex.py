import os, re
BASE = r"D:/自制产物/Gravend 汉化"
s = "When you level up, you gain 属性 based on your current 职业. By donating all your 经验, you can level up again as a different 职业, potentially with better 属性成长. Your 等级上限 stays the same."
p = r"^When\ you\ level\ up,\ you\ gain\ (\S+)\ based\ on\ your\ current\ (\S+)\.\ By\ donating\ all\ your\ (\S+),\ you\ can\ level\ up\ again\ as\ a\ different\ (\S+),\ potentially\ with\ better\ (\S+)\ growth\.\ Your\ (\S+)\ stays\ the\ same\.$"
m = re.search(p, s)
print("MATCH", bool(m), m.groups() if m else None)
print("LEN", len(s), "ENDCHAR", repr(s[-1]))
