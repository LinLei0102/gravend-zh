import json, os
BASE = r"D:/自制产物/Gravend 汉化"
p = os.path.join(BASE, "data/dom_dict2.json")
d = json.load(open(p, encoding="utf-8"))
exact = {
 "Abilities": "能力", "Apply auxiliary favorite gear": "装备辅助收藏装备", "Apply favorite gear": "装备收藏装备",
 "Assign Chord": "指派组合键", "Assign Single": "指派单键", "Back / close": "返回 / 关闭",
 "Chord": "组合键", "Chord-capable": "支持组合键",
 "Cleanse Current Owned Tile": "净化当前所属地块", "Clear Toasts": "清除提示",
 "Confront Current Tile Lurker": "直面当前地块的潜伏者", "Disable": "禁用",
 "D-Pad Up": "十字键 上", "D-Pad Down": "十字键 下", "D-Pad Left": "十字键 左", "D-Pad Right": "十字键 右",
 "If your controller is not detected, press any controller button once, then try changing a binding again.": "若未检测到你的手柄，请先按一下任意手柄按键，然后再尝试重新绑定。",
 "Keyboard + Gamepad": "键盘 + 手柄", "Loadouts": "配装", "Menu": "菜单",
 "Move East": "向东移动", "Move North": "向北移动", "Move South": "向南移动", "Move West": "向西移动",
 "Movement": "移动", "Open Abilities": "打开能力", "Open Character": "打开角色", "Open Gear": "打开装备",
 "Open Golems": "打开魔像", "Open HUD Widgets": "打开 HUD 组件", "Open Indexes": "打开索引",
 "Open Inventory": "打开物品栏", "Open Magic": "打开魔法", "Open Map Screen": "打开地图",
 "Open Quests": "打开任务", "Open teleport map": "打开传送地图", "Pause movement": "暂停移动",
 "Progression": "进度",
 "Rebind any action to a single input or a multi-input chord. Gameplay hotkeys are disabled while this screen is open.": "可将任意动作绑定为单个输入或组合键。此界面打开时，游戏内热键会被禁用。",
 "Reset": "重置", "Reset all": "全部重置", "Screens": "界面",
 "Search actions, keys, gamepad buttons, unassigned, disabled...": "搜索动作、按键、手柄按钮、未指派、已禁用……",
 "Search controls": "搜索操作", "Set auxiliary favorite gear": "设置辅助收藏装备",
 "Set favorite gear": "设置收藏装备", "Single": "单键", "Space": "空格",
 "Toggle AP Gain": "切换 AP 获取", "Toggle XP Gain": "切换 XP 获取",
 "Toggle Left Sidebar": "切换左侧栏", "Toggle Right Sidebar": "切换右侧栏",
 "Toggle Top Status Bar": "切换顶部状态栏", "Toggle Vaulted Gear Stats": "切换库存装备属性",
 "Toggle full map": "切换全图", "Toggle hunt mode": "切换狩猎模式", "Unassigned": "未指派",
 "Use max quick slot 1": "使用最大快捷槽 1", "Use max quick slot 2": "使用最大快捷槽 2",
 "Use quick slot 1": "使用快捷槽 1", "Use quick slot 2": "使用快捷槽 2",
 "Use weapon active": "使用武器主动", "Use weapon active + quick slot 1": "使用武器主动 + 快捷槽 1",
 "Dispatch Work Crew: Causal Anchor": "派遣工队：因果锚点", "Dispatch Work Crew: Fort": "派遣工队：堡垒",
 "Dispatch Work Crew: Nature Trail": "派遣工队：自然小径", "Dispatch Work Crew: Pillbox": "派遣工队：掩体",
 "Dispatch Work Crew: Planck Road": "派遣工队：普朗克之路", "Dispatch Work Crew: Rail Road": "派遣工队：铁道",
 "Dispatch Work Crew: Watchtower": "派遣工队：瞭望塔",
 "Assassin": "刺客", "Bard": "吟游诗人", "Berserker": "狂战士", "Chemist": "化学家", "Knight": "骑士",
 "Monk": "武僧", "Officer": "军官", "Paladin": "圣骑士", "Priest": "牧师", "Thief": "盗贼",
 "Wanderer": "旅者", "Witch Hunter": "女巫猎人", "Wizard": "巫师",
 "{n} custom": "{n} 自定义", "{n} disabled": "{n} 已禁用", "{n} chord": "{n} 组合键",
 "{n} unassigned": "{n} 未指派", "{n} bindings": "{n} 个绑定",
 "Load active loadout {n}": "载入主动配装 {n}", "Load passive loadout {n}": "载入被动配装 {n}",
 "Use active ability {n}": "使用主动能力 {n}",
 "Skip {n} ticks with Plancks": "用普朗克跳过 {n} tick",
 "Toggle {job} Golem Stats": "切换{job}魔像属性",
}
for k, v in exact.items(): d[k] = v
jobs = ["Assassin","Bard","Berserker","Chemist","Knight","Monk","Officer","Paladin","Priest","Thief","Wanderer","Witch Hunter","Wizard"]
for j in jobs:
    d["Toggle " + j + " Golem Stats"] = "切换" + d[j] + "魔像属性"
json.dump(d, open(p,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("DICT", len(d))
