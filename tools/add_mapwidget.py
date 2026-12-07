import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Adaptive Size": "自适应尺寸",
 "Open Mini Map Widget": "打开小地图组件",
 "Mini Map": "小地图", "Mini Map Widget": "小地图组件",
 "Both": "两者", "Overlay": "覆盖层", "Floor": "楼层", "None": "无",
 "Art": "美术",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
