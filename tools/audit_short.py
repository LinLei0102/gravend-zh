# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
VERB = {
 "apply": ["应用","确定","套用"], "confirm": ["确认","确定"], "cancel": ["取消"], "save": ["保存","存档"],
 "close": ["关闭","关"], "open": ["打开"], "buy": ["购买","买"], "sell": ["出售","卖"], "equip": ["装备"],
 "remove": ["移除","卸下","删除"], "add": ["添加","增加"], "edit": ["编辑","修改"], "delete": ["删除"],
 "clear": ["清除","清空"], "reset": ["重置"], "start": ["开始"], "continue": ["继续"], "back": ["返回","后退"],
 "next": ["下一步","继续"], "done": ["完成","好了"], "select": ["选择"], "choose": ["选择"], "set": ["设定","设置"],
 "enable": ["启用","开启"], "disable": ["禁用","关闭"], "allow": ["允许"], "show": ["显示"], "hide": ["隐藏"],
 "check": ["检查","查看"], "claim": ["领取","占领"], "enter": ["进入"], "leave": ["离开"], "retry": ["重试"],
 "import": ["导入"], "export": ["导出"], "copy": ["复制"], "paste": ["粘贴"], "update": ["更新"], "refresh": ["刷新"],
 "restore": ["恢复"], "repair": ["修理"], "build": ["建造","建"], "craft": ["制作"], "mine": ["开采","挖掘"],
}
flag = []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    if len(k) > 34 or "\n" in k:
        continue
    v2 = v.strip()
    reason = None
    if ("\n\n" in v2) or v2.startswith("“") or v2.startswith('"'):
        reason = "对话框塞给短按钮"
    elif len(k) <= 22 and len(v2) >= 22 and k.rstrip().endswith(("e","d","s","y","r","n","t","g","p","l","w","h","k","m","v","c","x","z","o","i","a","u","f","b","j","q")) and "。" in v2:
        reason = "短标签配整句"
    if reason is None:
        low = k.lower()
        for verb, zh in VERB.items():
            if re.match(r"^" + verb + r"\b", low):
                if not any(z in v2 for z in zh):
                    reason = "动词不符(" + verb + ")"
                break
    if reason:
        flag.append((reason, k, v2))
print("FLAGGED", len(flag))
from collections import Counter
print(Counter(f[0].split("(")[0] for f in flag))
for r, k, v in flag[:25]:
    print(" ", r, "|", repr(k)[:44], "=>", repr(v)[:38])
