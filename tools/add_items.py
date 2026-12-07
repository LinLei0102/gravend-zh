import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
M = {"Antblade":"蚁刃","Bookmark":"书签","Boombox":"手提音响","Burner":"燃烧器","Dagger":"匕首",
"Eyepatch":"眼罩","Flute":"长笛","Goggles":"护目镜","Half-Truth":"半真话","Harmonica":"口琴",
"Holdout":"备用武器","REDACTED":"已删节","Mace":"钉头锤","Mattock":"鹤嘴锄","Mortar":"研钵",
"Newspaper":"报纸","Pestle":"研杵","Rifle":"步枪","Teapot":"茶壶","Telescope":"望远镜",
"Trumpet":"小号","Violin":"小提琴"}
n=0
for k,v in M.items():
    if k not in d: n+=1
    d[k]=v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
o = json.load(open(os.path.join(BASE,"data/objects.json"), encoding="utf-8"))
print("ADDED", n)
print("OTHERS_MISSING:")
for e in o["others"]:
    if e["name"] not in d: print("  ", e["id"], "|", e["name"], "|", (e["desc"] or "")[:60])
