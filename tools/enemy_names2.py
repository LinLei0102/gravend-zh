import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
M = {
"Cordyceps Ant":"虫草蚁","Cordyceps Possum":"虫草负鼠","The Cornstalker":"玉米潜行者","Corpse Fly":"尸蝇",
"East Fly Nest":"东蝇巢","The Flannel Man":"法兰绒人","Big Fungal Fish":"大型真菌鱼","Hazel":"榛",
"Haybale":"干草垛","Hogweed Matron":"猪草主母","North Fly Nest":"北蝇巢","Rabbit":"兔",
"Weed Hog":"杂草猪","West Fly Nest":"西蝇巢","Abyssal Magus":"深渊法师","Deep Sorcerer":"深层术士",
"Eastern Tentacle":"东触手","Northeastern Tentacle":"东北触手","Northern Tentacle":"北触手",
"Northwestern Tentacle":"西北触手","School of Piranha":"食人鱼群","Southeastern Tentacle":"东南触手",
"Southern Tentacle":"南触手","Southwestern Tentacle":"西南触手","Western Tentacle":"西触手",
"Arch Wizard":"大巫师","The Bull on the Line":"绳上的公牛","Veteran General":"老兵将军","Mother":"「母亲」",
"Nomad":"游牧民","Rail Rhino":"铁轨犀","Veteran Soldier":"老兵","Trash Gull":"垃圾鸥",
"Void Acolyte":"虚空侍僧","Veteran Wizard":"老兵巫师","The Eternal Rest":"永眠","Death's Shadow":"死亡之影",
"The Howling":"嚎叫","Shadow of Rage":"怒火之影","Chemical Shadow":"化学之影",
"Hypocritical Shadow":"虚伪之影","Pompous Squire":"浮夸侍从","The Fallen Beacon":"陨落信标",
}
n=0
for k,v in M.items():
    if k not in d: n+=1
    d[k]=v
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", n, "TOTAL", len(d))
