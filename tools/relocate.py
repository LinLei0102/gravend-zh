import os, shutil
BASE = r"D:/自制产物/Gravend 汉化"
SRC = os.path.join(BASE, "data"); DST = os.path.join(BASE, "extracted/data")
moved = skipped = 0
for sub in ["dialogue", "uiText", "locales"]:
    s = os.path.join(SRC, sub)
    if not os.path.isdir(s): continue
    for root, dirs, files in os.walk(s):
        for f in files:
            if not f.endswith(".yml"): continue
            sp = os.path.join(root, f)
            rel = os.path.relpath(sp, SRC)
            dp = os.path.join(DST, rel)
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            if os.path.exists(dp): skipped += 1; continue
            shutil.copy2(sp, dp); moved += 1
print("MOVED", moved, "SKIPPED_EXISTING", skipped)
