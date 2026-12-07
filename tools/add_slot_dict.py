import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
add = {
 "Use Slot {n}'s settings": "使用存档 {n} 的设置",
 "Use the vanity slot's settings": "使用虚荣存档的设置",
 "These will change in your saves:": "以下内容将在你的存档中改变：",
 "Apply to all saves": "应用到所有存档",
 "Vanity slot": "虚荣存档",
 "Every save already uses these settings.": "每个存档都已经在使用这些设置。",
 "Load a save to copy its settings.": "载入一个存档以复制它的设置。",
 "Done. Every save on this device now uses these settings.": "完成。本设备上每个存档现在都使用这些设置。",
}
d.update(add)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
