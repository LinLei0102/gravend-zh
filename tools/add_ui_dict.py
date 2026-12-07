import json, os, yaml
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
pairs = {
 "Menu": "菜单", "Scale": "缩放", "← Back": "← 返回", "System": "系统",
 "Got it": "知道了", "Dimmer": "遮暗", "Motion": "动效", "Cancel": "取消",
 "Display": "显示", "Jump to": "跳转至", "Refocus": "重新聚焦", "Default": "默认",
 "Autosave": "自动存档", "Interface": "界面", "Legacy UI": "旧版界面",
 "Experimental": "实验性", "Notifications": "通知", "Reset to 100%": "重置为 100%",
 "No saves yet.": "还没有存档。", "Search settings...": "搜索设置……",
 "Apply sidebar scale": "应用侧栏缩放", "Autosave frequency:": "自动存档频率：",
 "Top HUD scale percentage": "顶部 HUD 缩放百分比",
 "Sidebar scale percentage": "侧栏缩放百分比",
 "Gameplay content scale percentage": "玩法内容缩放百分比",
 "Some settings are now shared": "部分设置现已共享",
 "Shared by every save on this device once you change them.": "一旦你更改，本设备上的每个存档都会共用这些设置。",
 "Default is 15s. Manual saves still happen immediately when allowed.": "默认 15 秒。允许时，手动存档仍会立即执行。",
 "When you change a setting in Display, Interface, Notifications, Controls, System or Legacy UI, every save on this device uses it. Settings you haven't changed still come from each save. Your save files aren't changed.": "当你更改「显示」「界面」「通知」「操作」「系统」或「旧版界面」中的设置时，本设备上的每个存档都会使用该设置。你没有更改的设置仍来自各自的存档。你自己的存档文件不会被改动。",
 "Top HUD scale: {p}%": "顶部 HUD 缩放：{p}%",
 "Sidebar scale: {p}%": "侧栏缩放：{p}%",
 "Gameplay content scale: {p}%": "玩法内容缩放：{p}%",
 "Current: {p}%. Changes won't affect the layout until Apply.": "当前：{p}%。在点击「应用」之前，更改不会影响布局。",
 "Controls": "操作", "Settings": "设置", "HUD": "HUD",
}
for k, v in pairs.items(): d[k] = v
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))

# 顺手把 zh yml 里仍是英文的 scaleControl 等值补上（数据层正路）
Z = os.path.join(BASE, "extracted/data/locales/zh-Hans/uiText/settings.yml")
z = yaml.safe_load(open(Z, encoding="utf-8"))
sc = z.setdefault("scaleControl", {})
sc["reset"] = "重置为 100%"
sc["apply"] = "应用侧栏缩放"
sc["cancel"] = "取消"
sc["pendingNote"] = "当前：{percent}%。在点击「应用」之前，更改不会影响布局。"
z.setdefault("screen", {})["searchPlaceholder"] = "搜索设置……"
open(Z, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(z, allow_unicode=True, sort_keys=False, width=100000))
print("YML_SETTINGS_PATCHED")
