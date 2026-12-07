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
 "claim": ["领取","占领"], "enter": ["进入"], "leave": ["离开"], "import": ["导入"], "export": ["导出"],
 "copy": ["复制"], "update": ["更新"], "refresh": ["刷新"], "build": ["建造","建"], "craft": ["制作"],
 "warn": ["警告"], "kill": ["杀"], "accept": ["接受"], "refuse": ["拒绝"], "swear": ["发誓"], "give": ["给","交"],
 "take": ["拿","取","收"], "pay": ["支付","付"], "report": ["报告","汇报"], "return": ["返回","归还"],
}
A, B, C, D = [], [], [], []
for k, v in d.items():
    if not isinstance(v, str):
        continue
    v2 = v.strip()
    kq = k.strip().startswith('"')
    vq = v2.startswith("“") or v2.startswith('"')
    if kq and not vq:
        A.append((k, v2))
    if not kq and vq and len(k) <= 40:
        B.append((k, v2))
    if k.count("\n\n") >= 2 and v2.count("\n\n") == 0:
        D.append((k, v2))
    low = k.lower()
    for verb, zh in VERB.items():
        if re.match(r"^" + verb + r"\b", low):
            if not any(z in v2 for z in zh):
                C.append((verb, k, v2))
            break
print("A_引号丢", len(A), "B_多引号", len(B), "C_动词", len(C), "D_换行丢", len(D))
for t, arr in (("A", A), ("B", B), ("C", C), ("D", D)):
    for row in arr[:8]:
        print(t, "|", repr(row[-2])[:46], "=>", repr(row[-1])[:40])
