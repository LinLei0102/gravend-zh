import os, yaml, re
BASE = r"D:/自制产物/Gravend 汉化"
P = os.path.join(BASE, "extracted/data/locales/zh-Hans/uiText/settings.yml")
d = yaml.safe_load(open(P, encoding="utf-8"))
T = {
"screen.noMatchesTitle": "无匹配项",
"screen.noMatchesBody": "没有匹配「{query}」的设置。试试更短的关键词。",
"screen.jumpTo": "跳转至",
"screen.scopeGlobal": "一旦你更改，本设备上的每个存档都会共用这些设置。",
"screen.scopeSavePref": "仅随此存档保存。",
"screen.scopeMixed": "其中一部分由本设备所有存档共用，其余随此存档保存。",
"screen.sharedNoticeTitle": "部分设置现已共享",
"screen.sharedNoticeBody": "当你更改「显示」「界面」「通知」「操作」「系统」或「旧版界面」中的设置时，本设备上的每个存档都会使用该设置。你没有更改的设置仍来自各自的存档。你自己的存档文件不会被改动。",
"screen.sharedNoticeDismiss": "知道了",
"categories.legacy": "旧版界面",
"settings.widgetLayoutDefaults.saveAsDefault": "保存为默认",
"settings.widgetLayoutDefaults.applyDefault": "应用默认",
"settings.widgetLayoutDefaults.clearDefault": "清除默认",
"settings.widgetLayoutDefaults.exportImport": "导出 / 导入……",
"settings.widgetLayoutDefaults.noSavedLayout": "没有找到已保存的组件布局。",
"settings.autosaveIntervalMs.defaultNote": "默认为 {interval}。允许时，手动存档仍会立即执行。",
"settings.applySaveSettingsToAll.review": "以下内容将在你的存档中改变：",
"settings.applySaveSettingsToAll.slot": "存档 {slot}",
"settings.applySaveSettingsToAll.vanitySlot": "虚荣存档",
"settings.applySaveSettingsToAll.confirm": "应用到所有存档",
"settings.applySaveSettingsToAll.nothingToApply": "每个存档都已经在使用这些设置。",
"settings.applySaveSettingsToAll.notLoaded": "载入一个存档以复制它的设置。",
"settings.applySaveSettingsToAll.applied": "完成。本设备上每个存档现在都使用这些设置。",
"settings.applySaveSettingsToAll.keybindsOne": "{count} 个按键绑定",
"settings.applySaveSettingsToAll.keybindsMany": "{count} 个按键绑定",
"settings.useSlotSettings.slotButton": "使用存档 {slot} 的设置",
"settings.useSlotSettings.vanityButton": "使用虚荣存档的设置",
"settings.useSlotSettings.noSaves": "还没有存档。",
"scaleControl.heading": "{label}：{percent}%",
"scaleControl.headingPending": "{label}：{percent}%（未应用）",
}
def setp(root, path, val):
    parts = re.findall(r"[^.\[\]]+|\[\d+\]", path)
    cur = root
    for i, p in enumerate(parts):
        last = i == len(parts) - 1
        if p.startswith("["):
            idx = int(p[1:-1])
            if not isinstance(cur, list): return False
            while len(cur) <= idx: cur.append({})
            if last: cur[idx] = val; return True
            cur = cur[idx]
        else:
            if not isinstance(cur, dict): return False
            if last: cur[p] = val; return True
            cur = cur.setdefault(p, {})
    return False
ok = sum(1 for k, v in T.items() if setp(d, k, v))
print("APPLIED", ok, "OF", len(T))
open(P, "w", encoding="utf-8", newline=chr(10)).write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100000))
