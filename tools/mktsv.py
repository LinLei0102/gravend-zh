import json
d=json.load(open(r"D:/自制产物/Gravend 汉化/data/todo.json",encoding="utf-8"))
with open(r"D:/自制产物/Gravend 汉化/data/todo.tsv","w",encoding="utf-8",newline=chr(10)) as f:
    for i,t in enumerate(d):
        en=t["en"].replace(chr(10),"  ").replace(chr(9)," ")
        f.write(str(i)+chr(9)+t["path"]+chr(9)+t["key"]+chr(9)+en+chr(10))
print("ROWS",len(d))
