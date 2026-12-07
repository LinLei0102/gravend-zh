import os, json, re, collections, yaml
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE, "extracted/data")
ZH = os.path.join(EN, "locales/zh-Hans")

def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = prefix + "." + str(k) if prefix else str(k)
            out.update(flatten(v, key))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(flatten(v, prefix + "[" + str(i) + "]"))
    else:
        out[prefix] = obj
    return out

en_files = []
for root, dirs, files in os.walk(EN):
    parts = root.replace(os.sep, "/").split("/")
    if "locales" in parts: continue
    for f in files:
        if f.endswith(".yml"):
            en_files.append(os.path.relpath(os.path.join(root, f), EN).replace(os.sep, "/"))
print("EN_FILES", len(en_files))
missing_file = []; stats = collections.Counter(); per_file = {}
for rel in sorted(en_files):
    enp = os.path.join(EN, rel); zhp = os.path.join(ZH, rel)
    try:
        en = yaml.safe_load(open(enp, encoding="utf-8")) or {}
        ef = flatten(en)
    except Exception as e:
        stats["en_parse_error"] += 1; continue
    if not os.path.exists(zhp):
        missing_file.append(rel); stats["no_zh_file"] += 1
        per_file[rel] = {"missing_file": True, "keys": len(ef)}
        continue
    try:
        zh = yaml.safe_load(open(zhp, encoding="utf-8")) or {}
        zf = flatten(zh)
    except Exception as e:
        stats["zh_parse_error"] += 1; per_file[rel] = {"parse_error": str(e)}; continue
    keys = [k for k, v in ef.items() if isinstance(v, str) and v.strip()]
    miss = [k for k in keys if k not in zf]
    same = [k for k in keys if k in zf and isinstance(zf[k], str) and zf[k].strip() == ef[k].strip()]
    stats["keys"] += len(keys); stats["missing_keys"] += len(miss); stats["same_as_en"] += len(same)
    if miss or same:
        per_file[rel] = {"keys": len(keys), "missing": miss[:12], "missing_n": len(miss), "same": same[:12], "same_n": len(same)}
print("STATS", dict(stats))
print("MISSING_FILES", len(missing_file), missing_file[:10])
print("FILES_WITH_GAPS", len(per_file))
json.dump({"stats": dict(stats), "missing_file": missing_file, "per_file": per_file},
          open(os.path.join(BASE, "data/coverage.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK")
