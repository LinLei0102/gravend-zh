import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Hide Quick Slots Widget": "隐藏快捷槽组件",
 "Hide Standalone Bar": "隐藏独立能力栏",
 "Standalone": "独立", "Standalone Bar": "独立能力栏", "Widget": "组件",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
