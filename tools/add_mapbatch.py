import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "UNTRACK QUEST": "取消追踪任务", "TRACK QUEST": "追踪任务",
 "Untrack Quest": "取消追踪任务", "Track Quest": "追踪任务",
 "Known location: {x}": "已知位置：{x}", "Known location:": "已知位置：",
 "Widget Layout Defaults": "组件布局默认值",
 "Full Size": "全尺寸", "Hide Mini Map Widget": "隐藏小地图组件",
 "AREA MAP ({n}×{n})": "区域地图（{n}×{n}）", "AREA MAP": "区域地图",
 "Heal me": "治疗我",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
