import os, yaml, json
BASE = r"D:/自制产物/Gravend 汉化"
EN = os.path.join(BASE, "extracted/data")
ZH = os.path.join(EN, "locales/zh-Hans")
PZ = os.path.join(BASE, "pristine_zh")
ALLOWED = {"id","label","description","onApply","onExpire","onStep","onTick","onCombatTurn","onBeforeAction","onVictory","then","else","text"}

def filter_to(base, cur):
    if isinstance(base, dict):
        if not isinstance(cur, dict): return None
        out = {}
        for k, v in base.items():
            if k in cur:
                f = filter_to(v, cur[k])
                if f is not None: out[k] = f
        return out
    if isinstance(base, list):
        if not isinstance(cur, list): return None
        return [filter_to(b, cur[i]) if i < len(cur) else None for i, b in enumerate(base)]
    return cur if cur is not None else base

stats = {"filtered": 0, "status_new": 0, "dropped": 0, "kept_empty": 0}
for root, dirs, files in os.walk(ZH):
    for f in sorted(files):
        if not f.endswith(".yml"): continue
        p = os.path.join(root, f)
        rel = os.path.relpath(p, ZH).replace(os.sep, "/")
        cur = yaml.safe_load(open(p, encoding="utf-8")) or {}
        pz = os.path.join(PZ, rel.replace("/", os.sep))
        if os.path.exists(pz):
            base = yaml.safe_load(open(pz, encoding="utf-8")) or {}
            out = filter_to(base, cur)
            if not out:
                os.remove(p); stats["kept_empty"] += 1; continue
            open(p, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=100000))
            stats["filtered"] += 1
            continue
        if rel.startswith("statuses/"):
            ep = os.path.join(EN, rel.replace("/", os.sep))
            en = yaml.safe_load(open(ep, encoding="utf-8")) if os.path.exists(ep) else {}
            out = {}
            if en.get("id"): out["id"] = en["id"]
            if isinstance(cur.get("label"), str): out["label"] = cur["label"]
            if isinstance(cur.get("description"), str): out["description"] = cur["description"]
            for k in ("onApply", "onExpire", "onStep", "onTick", "onCombatTurn", "onBeforeAction", "onVictory"):
                if isinstance(en.get(k), list):
                    arr = []
                    ce = cur.get(k) if isinstance(cur.get(k), list) else []
                    for i, el in enumerate(en[k]):
                        z = ce[i] if i < len(ce) else None
                        txt = z.get("text") if isinstance(z, dict) else None
                        arr.append({"text": txt} if isinstance(txt, str) and txt.strip() else None)
                    out[k] = arr
            open(p, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=100000))
            stats["status_new"] += 1
            continue
        os.remove(p); stats["dropped"] += 1
print(stats)
