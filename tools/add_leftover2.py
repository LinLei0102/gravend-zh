import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
NL = chr(10)
en = "The Destroying Angel studies you for a long moment." + NL+NL + '"You came back."' + NL+NL + '"The anchor remembers you now. It does not need feeding."' + NL+NL + '"Shall one of us die again?"'
zh = "毁灭天使久久地打量着你。" + NL+NL + "“你回来了。”" + NL+NL + "“锚点如今记得你了。它不再需要喂养。”" + NL+NL + "“我们之中，要再死一次吗？”"
d[en] = zh
# 行级兜底：把每段也单独收录，防节点被拆
for a, b in zip(en.split(NL+NL), zh.split(NL+NL)):
    if len(a.strip()) >= 8: d.setdefault(a.strip(), b.strip())
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
