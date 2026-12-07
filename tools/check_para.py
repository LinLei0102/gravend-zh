import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE,"data/dom_dict2.json"), encoding="utf-8"))
probes = ["When auto-casting is enabled, you will automatically cast the equipped spell whenever you attack. You can disable auto-casting to preserve Fuel.",
"Spell damage bypasses enemy", "Spell damage bypasses enemy ", "From Slime", "法术伤害", "自动消耗"]
for p in probes:
    print(("OK   " if p in d else "MISS "), repr(p)[:90])
# 该段落在 bundle 里?
b = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
print("bundle has paragraph:", "When auto-casting is enabled" in b)
print("bundle has spell dmg:", b.count("Spell damage bypasses enemy"))
