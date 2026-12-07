# -*- coding: utf-8 -*-
M = {
0:"下一层，你将作为一名{job}工作。",
1:"你醒来时成了一名{job}。似乎没人察觉有什么不同。",
2:"你的职业伤不到它。所需职业：{job}。",
3:"🪲🥊 甲壳连击（第 {hitIndex} 击）猛击{enemyName}，造成 {hitDamage} 点伤害（{rollPercent}%）。",
4:"🪲🥊 合计：{totalDamage} —— {enemyName}倒下了！",
5:"💀🪓 「柔韧之镰」毫无阻碍地收割了{enemyName}。",
6:"🔆 你发射了聚变炮。{enemyName}被抹除，并有 99 次附带击杀计入你当前地块。（-1K 电力）",
7:"💀🪓 「马骨镰刀」以一记终结之挥收割了{enemyName}。",
8:"你的猎犬牵制住{enemyName}，你绕过它的防御，造成 {damage} 点伤害！",
9:"{enemyName}被你的猎犬分散了注意，你抓住空隙给出致命一击，造成 {damage} 点伤害！",
10:"🪨🥊 石鼓（第 {hitIndex} 击）砸在{enemyName}身上，造成 {hitDamage} 点伤害（{rollPercent}%）。",
11:"🪨 合计：{totalDamage} —— {enemyName}碎裂倒下。",
12:"🥊 连击（第 {hitIndex} 击）击中{enemyName}，造成 {hitDamage} 点伤害（{rollPercent}%）。",
13:"🥊 合计：{totalDamage} —— {enemyName}倒下了！",
14:"干得漂亮。{enemyName}本就已经死了；你只是让它正式一点。（+100 刺客代币）",
15:"干得干净。{enemyName}消失得无影无踪。（+1 刺客代币）",
16:":rage: 你的口香糖用完了。合计：{totalDamage} —— {enemyName}已经没有屁股可踢了！",
17:":rage: 你被和我关在了一起。合计：{totalDamage} —— {enemyName}先撑不住了！",
18:":rage: 合计：{totalDamage} —— 现在{enemyName}知道是谁在敲门了！",
19:":rage: 合计：{totalDamage} —— {enemyName}可不是你听说过的哪个国家！",
20:":rage: 你可算赶到了 —— {enemyName}受到 {damage} 点伤害。",
21:":rage: 你可算赶到了 —— {enemyName}受到 {damage} 点伤害，然后跑得更快。",
22:"🐇 千手（第 {hitIndex} 击）击中{enemyName}，造成 {hitDamage} 点伤害（{rollPercent}%）。",
23:"🐇 千手合计：{totalDamage} —— {enemyName}被彻底压制。",
24:"你命令 1 名战斗魔像为事业赴死。{enemyName}被立即处决。",
25:"你命令 {combatGolemsSpent} 名战斗魔像为事业赴死。{enemyName}被立即处决。",
26:"你绕着{enemyName}走太空步，但没有行动点可偷。",
27:"你绕着{enemyName}走太空步，偷到 {apGained} 点行动点。",
28:"{enemyName}身上没有值得偷的东西。",
29:"你想抢{enemyName}，但它把值钱的东西藏得太好。（{successPercent}% 成功率）",
30:"你没在{enemyName}身上找到值得拿的东西。",
31:"你抢了{enemyName}，偷到{itemName}。（{successPercent}% 成功率）",
32:"你抢了{enemyName}，偷到{quantity} 个{itemName}。（{successPercent}% 成功率）",
33:":burn: 闪燃又烧掉你 {damage} 点生命！",
34:":blizzard: 严寒又夺走你 {damage} 点生命！",
35:":blizzard: 骤冻又夺走你 {damage} 点生命！",
36:":blizzard: 致命霜冻撕走你 {damage} 点生命！",
37:":milky_way: 残余辐射又带走你 {damage} 点生命！",
38:":milky_way: 闪燃又灼去你 {damage} 点生命！",
39:":milky_way: 深空严寒又夺走你 {damage} 点生命！",
40:":milky_way: 骤冻又夺走你 {damage} 点生命！",
41:":milky_way: 致命虚空之寒撕走你 {damage} 点生命！",
42:"{enemyName}被你手上的热油烫伤了！",
43:"{enemyName}中毒了！",
44:"{enemyName}被你有毒的身体毒到了！",
45:"这一击落空了。{enemyName}仍然被烧到。",
46:"text=你被错误归档为一名{job}。",
}
import os, re, json
BASE = r"D:/自制产物/Gravend 汉化"
s = open(os.path.join(BASE,"dist/assets/index-dyHaWIeK.js"), encoding="utf-8").read()
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
pat = re.compile(r'"((?:[^"\\]|\\.){10,220})"')
seen, out = set(), []
for m in pat.finditer(s):
    v = m.group(1)
    if v in d or v in seen: continue
    if "{" not in v: continue
    if not re.search(r'\{(enemyName|damage|damageCompact|spell|job|name|status|target)\}', v): continue
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if not re.search(r'[A-Z]{1}[a-z]{2,}', v): continue
    seen.add(v); out.append(v)
n = 0
for i, zh in M.items():
    if i < len(out):
        d[out[i]] = zh; n += 1
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("ADDED", n, "TOTAL", len(d), "LEFT", len(out)-n)
