import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "You strike the {x} with iron resolve and brace yourself.": "你以钢铁般的决心击向{x}，并稳住身形。",
 "You strike the {x} with iron resolve and brace yourself": "你以钢铁般的决心击向{x}，并稳住身形",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
