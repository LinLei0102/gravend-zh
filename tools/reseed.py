import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
src = open(os.path.join(BASE,"site-original/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
pairs = [(p, v) for p, v in re.findall('"([^"]*[.]yml)":([A-Za-z_$][A-Za-z0-9_$]*)', src) if "locales/zh-Hans" in p]
orig = set(p.split("locales/zh-Hans/",1)[1] for p, v in pairs)
print("ORIG_ZH", len(orig))
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
removed = 0
for root, dirs, files in os.walk(ZH):
    for f in files:
        if not f.endswith(".yml"): continue
        rel = os.path.relpath(os.path.join(root,f), ZH).replace(os.sep, "/")
        if rel not in orig:
            os.remove(os.path.join(root,f)); removed += 1
print("REMOVED_NEW_ZH", removed)

# patch merge scripts to seed from English
for name in ["merge.py", "merge_dialogue.py"]:
    fp = os.path.join(BASE, "tools", name)
    s = open(fp, encoding="utf-8").read()
    old = "        else:\n            cache[p] = {}"
    if old in s:
        s = s.replace(old, "        else:\n            ep = os.path.join(BASE, 'extracted/data', p.replace('/', os.sep))\n            cache[p] = (yaml.safe_load(open(ep, encoding='utf-8')) or {}) if os.path.exists(ep) else {}")
        open(fp, "w", encoding="utf-8").write(s)
        print("PATCHED", name)
    else:
        print("PATTERN_MISS", name)
