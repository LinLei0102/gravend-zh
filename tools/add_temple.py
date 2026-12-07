import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE,"data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
d.update({
 "Next": "下一步",
 "GATHER": "采集",
 "(need {x} more)": "（还需 {x}）",
 "{a}/{b} (need {c} more)": "{a}/{b}（还需 {c}）",
 "Upgrading this temple by {x} makes each {y} (boosting your prestige multiplier). Requires the {z} job.":
   "通过{x}升级这座神殿，会让每座{y}提升神殿之力（提升你的威望倍率）。需要{z}职业。",
 "Requires the {x} job.": "需要{x}职业。",
 "When you level up, you gain {a} based on your current {b}. By donating all your XP, you can level up again as a different {b}, potentially with better {a} growth. Your {c} stays the same.":
   "升级时，你会根据当前{b}获得{a}。捐出全部经验后，你可以作为另一个{b}再次升级，可能获得更好的{a}成长。你的{c}保持不变。",
 "Through True Memory Recall, Excess {a} can be used to permanently increase {b}.":
   "通过真忆回溯，多余的{a}可用于永久提升{b}。",
 "Spend donated {a} to permanently sanctify passive abilities so they are always {b} and use no {c}.":
   "消耗捐献的{a}，永久圣化被动能力，使其始终处于{b}状态且不占用{c}。",
})
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(d))
