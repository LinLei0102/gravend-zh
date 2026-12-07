import os
BASE = r"D:/自制产物/Gravend 汉化"
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
PZ = os.path.join(BASE, "pristine_zh")
n = 0
for root, dirs, files in os.walk(os.path.join(ZH, "dialogue")):
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, ZH)
        if not os.path.exists(os.path.join(PZ, rel)):
            os.remove(p); n += 1
print("REMOVED_DIALOGUE_OVERLAYS", n)
