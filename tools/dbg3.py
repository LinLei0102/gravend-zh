import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
src = open(BASE + "/site-original/_raw/index-dyHaWIeK.js", encoding="utf-8").read()
pairs = [(p, v) for p, v in re.findall('"([^"]*[.]yml)":([A-Za-z_$][A-Za-z0-9_$]*)', src) if "locales/zh-Hans" in p]
bundle_zh = set(p.replace("../../", "src/") for p, v in pairs)
tree = set()
ZH = os.path.join(BASE, "extracted/data/locales/zh-Hans")
for root, dirs, files in os.walk(ZH):
    for f in files:
        if f.endswith(".yml"):
            rel = os.path.relpath(os.path.join(root, f), ZH).replace(os.sep, "/")
            tree.add(rel)
print("BUNDLE_ZH", len(bundle_zh), "TREE", len(tree))
missing_in_bundle = [t for t in tree if not any(b.endswith("/locales/zh-Hans/" + t) for b in bundle_zh)]
print("NOT_IN_BUNDLE", len(missing_in_bundle), missing_in_bundle[:10])
for kw in ['children:"Settings"', '"Settings"', '"Controls"', "Join the Gravend Discord"]:
    ms = list(re.finditer(re.escape(kw), src))
    print("###", kw, len(ms))
    for m in ms[:3]:
        print("   ", src[max(0,m.start()-120):m.start()+120].replace(chr(10)," | "))
