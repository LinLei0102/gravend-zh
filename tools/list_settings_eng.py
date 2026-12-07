import json, os
BASE = r"D:/自制产物/Gravend 汉化"
keep = json.load(open(os.path.join(BASE, "data/ui_yml_keep.json"), encoding="utf-8"))
sel = [k for k in keep if k["file"] == "settings.yml"]
print("N", len(sel))
for i, k in enumerate(sel): print(i, "|", k["path"], "|", k["en"][:110])
