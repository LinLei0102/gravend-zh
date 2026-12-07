import json, os
BASE = r"D:/自制产物/Gravend 汉化/work2"
for i in (5,6,7):
    json.dump([], open(os.path.join(BASE, "chunk_%02d.json" % i), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({}, open(os.path.join(BASE, "out_%02d.json" % i), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
