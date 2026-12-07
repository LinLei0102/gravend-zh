import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
"Formula: {expr}": "公式：{expr}",
"(Owned: {n})": "（已拥有：{n}）",
"Owned: {n}": "已拥有：{n}",
"From {x}": "来自{x}",
"Open Abilities Widget": "打开能力组件",
"Open Standalone Bar": "打开独立能力栏",
"Open Gear Widget": "打开装备组件",
"UNLEARNED ({n})": "未学会（{n}）",
"PERMANENT ({n})": "永久（{n}）",
"PASSIVES ({n})": "被动（{n}）",
"ACTIVES ({n})": "主动（{n}）",
"Unlock · {n} AP": "解锁 · {n} AP",
"{x} ONLY": "仅限{x}",
"ALL GEAR · {n}": "全部装备 · {n}",
"COMPARE": "对比",
"Set Primary": "设为主手",
"Set Secondary": "设为副手",
"Unequip All": "全部卸下",
"Hide from quick equip panel ({x})": "在快捷装备面板中隐藏（{x}）",
"Sort:": "排序：",
"Hidden: {n}": "隐藏：{n}",
"Save & Quit to Title": "保存并退出到标题",
"Information Indexes": "信息索引",
"Close menu": "关闭菜单",
"Preparing…": "准备中……",
"Preparing...": "准备中……",
"[weapon]": "[武器]", "[accessory]": "[饰品]", "[armor]": "[护甲]", "[head]": "[头部]", "[body]": "[身体]",
}
for k, v in add.items(): d[k] = v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
