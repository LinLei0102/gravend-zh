import os, json, re
BASE = r"D:/自制产物/Gravend 汉化"
src = open(os.path.join(BASE,"dist/assets/zh-dialogue-patch.js"), encoding="utf-8").read()
i = src.find("__TEMPLATES__")
# 模板数组在文件中被替换成 JSON，直接找转义后的模式片段
for needle in ["level\\ up", "donating\\ all\\ your", "When\\ you"]:
    print(needle, "count:", src.count(needle))
m = re.search(r'\^When[^"]{0,400}', src)
print("SAMPLE", (m.group(0)[:300] if m else None))
