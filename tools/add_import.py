import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Import + use its settings": "导入并使用其设置",
 "Import a save into {x}. Upload a file or paste a code below.": "将存档导入到{x}。上传文件或在下方粘贴代码。",
 "Import a save into {x}": "将存档导入到{x}",
 "Upload a file or paste a code below.": "上传文件，或在下方粘贴代码。",
 "Import Save": "导入存档",
 "Choose File": "选择文件",
 "No file chosen": "未选择文件",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
