import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
en = "你抓住了你身为 Wanderer 的本能。老习惯。也许你本来就带着它们，也许是原野把它们还给了你。"
zh = "你抓住了你身为旅者的本能。老习惯。也许你本来就带着它们，也许是原野把它们还给了你。"
d[en] = zh
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
