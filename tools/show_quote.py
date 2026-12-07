# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
targets = ['"Ask Vell in the Market."', '"Sometimes pain is worth it."', '"Look, we\'re associated, and association is what i',
           '"The MycoFolk might have knowledge of such things."', '"One song, one glory', '"I don\\'t know how much it will help, but I will li']
for k, v in d.items():
    if not isinstance(v, str): continue
    if k.startswith('"Ask Vell') or k.startswith('"Sometimes pain') or k.startswith('"Look, we') or k.startswith('"The MycoFolk might have') or k.startswith('"One song, one glory') or k.startswith('"I don'):
        print("EN:", k.replace("\n", " | ")[:400])
        print("ZH:", str(v).replace("\n", " | ")[:120])
        print()
