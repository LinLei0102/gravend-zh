# -*- coding: utf-8 -*-
import json, os, re, collections
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
STOP = set("""the and you your for with that this are was have from they will not but can all any his her its our out into when what who how why one two are were been being has had does did"
""".split())
tokre = re.compile(r"[A-Za-z][A-Za-z'\-]{2,}")
cjk = re.compile(r"[\u4e00-\u9fff]{2,4}")

by_tok = collections.defaultdict(list)
for k, v in d.items():
    if not isinstance(v, str):
        continue
    toks = set(t.lower() for t in tokre.findall(k)) - STOP
    for t in toks:
        by_tok[t].append(v)

# 为每个英文词建立「高置信中文术语」集合
lex = {}
for t, vals in by_tok.items():
    if len(vals) < 5:
        continue
    cnt = collections.Counter()
    for v in vals:
        for term in set(cjk.findall(v)):
            cnt[term] += 1
    strong = [term for term, c in cnt.items() if c / len(vals) >= 0.5 and len(term) >= 2]
    if strong:
        lex[t] = strong

flags = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    toks = set(t.lower() for t in tokre.findall(k)) - STOP
    terms = set()
    for t in toks:
        if t in lex:
            terms.update(lex[t])
    if len(terms) < 2:
        continue
    if not any(term in v for term in terms):
        flags.append((k, v, sorted(terms)[:4]))
print("LEX_TOKENS", len(lex), "FLAGGED", len(flags))
for k, v, t in flags[:25]:
    print("  ", repr(k)[:52], "=>", repr(v)[:34], "| expect", t)
json.dump([[k, v] for k, v, _ in flags], open(os.path.join(BASE, "data/audit/lexflags.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
