# -*- coding: utf-8 -*-
import json, os, re
BASE = r"D:/自制产物/Gravend 汉化"
d = json.load(open(os.path.join(BASE, "data/dom_dict2.json"), encoding="utf-8"))
ks = list(d.keys())
TERMS = {
 "chef":"厨师","recipe":"配方","job":"职业","chemist":"化学家","cleanse":"净化","temple":"神殿",
 "altar":"祭坛","challenge":"挑战","chance":"概率","character":"角色","charcoal":"木炭","coal":"煤",
 "circuit":"电路","civic":"市政","claim":"占领","city":"城市","carpenter":"木匠","mason":"石匠",
 "catch":"接住","map":"地图","center":"居中","chipped":"缺损","chop":"砍伐","circle":"圆形",
 "circular":"环形","remove":"移除","add":"添加","edit":"编辑","search":"搜索","filter":"筛选",
 "sort":"排序","reset":"重置","start":"开始","continue":"继续","back":"返回","next":"下一步",
 "done":"完成","open":"打开","equip":"装备","unequip":"卸下","use":"使用","drop":"丢弃",
 "craft":"制作","cook":"烹饪","meal":"餐食","buff":"增益","status":"状态","effect":"效果",
 "duration":"持续","cooldown":"冷却","timer":"计时","interval":"间隔","progress":"进度",
 "total":"合计","current":"当前","max":"最大","min":"最小","value":"数值","amount":"数量",
 "count":"数量","type":"类型","name":"名称","description":"描述","note":"备注","warning":"警告",
 "error":"错误","loading":"加载","save":"存档","load":"读取","export":"导出","import":"导入",
 "copy":"复制","paste":"粘贴","download":"下载","upload":"上传","file":"文件","code":"代码",
 "chars":"字符","slot":"槽位","bonus":"加成","closed":"关闭","clear":"清除","click":"点击",
 "choose":"选择","item":"物品","weapon":"武器","armor":"护甲","shield":"盾","skill":"技能",
 "spell":"法术","damage":"伤害","health":"生命","mana":"魔力","stamina":"耐力","strength":"力量",
 "agility":"敏捷","magic":"魔法","defense":"防御","attack":"攻击","enemy":"敌人","boss":"首领",
 "level":"等级","experience":"经验","gold":"金币","shop":"商店","price":"价格","cost":"消耗",
 "upgrade":"升级","unlock":"解锁","locked":"锁定","quest":"任务","reward":"奖励","room":"房间",
 "floor":"楼层","depth":"深度","reality":"现实","void":"虚空","barrier":"屏障","corruption":"腐化",
 "settings":"设置","option":"选项","language":"语言","confirm":"确认","cancel":"取消","delete":"删除",
}
def toks(k):
    low = k.lower()
    return [t for t in TERMS if re.search(r"\b" + re.escape(t) + r"\b", low)]
def score(k, v):
    ts = toks(k)
    if not ts:
        return -1
    exp = set(TERMS[t] for t in ts)
    return sum(1 for e in exp if e in v)

n = len(ks)
shift = [False] * n
for i in range(n - 1):
    v = d[ks[i]]
    if not isinstance(v, str):
        continue
    if score(ks[i], v) == 0 and score(ks[i + 1], v) > 0 and score(ks[i + 1], d[ks[i + 1]]) == 0:
        shift[i] = True

runs, cur = [], []
for i in range(n):
    if shift[i]:
        cur.append(i)
    else:
        if len(cur) >= 2:
            runs.append((cur[0], cur[-1]))
        cur = []
if len(cur) >= 2:
    runs.append((cur[0], cur[-1]))

print("SHIFT_RUNS", len(runs))
for a, b in runs[:20]:
    print("--- run", a, b, "len", b - a + 1)
    for i in range(a, min(b + 1, a + 4)):
        print("   ", i, repr(ks[i])[:46], "=>", repr(str(d[ks[i]])[:34]))
