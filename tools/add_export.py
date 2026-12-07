import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Copy the code or download a file for backup / transfer.": "复制这段代码，或下载一个文件用于备份／迁移。",
 "Export code": "导出代码",
 "Download Save File": "下载存档文件",
 "Press Ctrl+C to copy.  Store it somewhere safe, this is your save.": "按 Ctrl+C 复制。请妥善保管，这就是你的存档。",
 "Press Ctrl+C to copy.": "按 Ctrl+C 复制。",
 "Store it somewhere safe, this is your save.": "请妥善保管，这就是你的存档。",
 "{n} chars": "{n} 字符",
 "{n} characters": "{n} 字符",
 "Slot {n}": "槽位 {n}",
 "Export Save": "导出存档",
 "Save Management": "存档管理",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
