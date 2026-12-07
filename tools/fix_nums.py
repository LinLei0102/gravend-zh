# -*- coding: utf-8 -*-
import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
fix = {
 'A delicious baked potato. Restores 100k HP and applies a hefty “fullness” buff.':
   '一个美味的烤土豆。恢复 100,000 点生命值，并施加厚重的“饱足”增益。',
 'Add 1000000000000x': '增加 1000000000000 倍',
 '2× speed': '2 倍速度',
 '3% chance to instantly slay the enemy.': '3% 概率立即斩杀敌人。',
 '4, 5, 6, 8, 9, 10: that number becomes the Point.': '4、5、6、8、9、10：该数字成为点数。',
 "4000 golems. Luckily, they can't die.": '4000 只魔像。幸运的是，它们不会死。',
 '5 paylines: 3 horizontal rows + 2 diagonals.': '5 条支付线：3 条横排 + 2 条对角。',
 'You cash in River Scrip. (+9K Silver)': '你兑换了河域代币。（+9K 银币）',
 'You feel comfortably full. (+90 HP per second.)': '你感觉很饱。（每秒 +90 生命。）',
 'You feel fairly full. (+270 HP per second.)': '你还算饱。（每秒 +270 生命。）',
 'You feel well fed. (+900 HP per second.)': '你吃得很饱。（每秒 +900 生命。）',
 'You feel so full. (+50k HP per second.)': '你太饱了。（每秒 +50k 生命。）',
 'You feel deliciously full. (+250k HP per second.)': '你饱得舒畅。（每秒 +250k 生命。）',
}
n = 0
for k, v in fix.items():
    if k in d:
        d[k] = v; n += 1
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("FIXED", n, "TOTAL", len(d))
