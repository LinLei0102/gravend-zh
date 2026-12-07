import json, io, os
BASE = r'D:/自制产物/Gravend 汉化'
p = os.path.join(BASE, 'data/dom_dict2.json')
d = json.load(io.open(p, encoding='utf-8'))
d.update(json.load(io.open(os.path.join(BASE, 'data/audit/fix16.json'), encoding='utf-8')))
json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
# 同时补进 zh-Hans controls.yml，让游戏原生就渲染中文
zp = os.path.join(BASE, 'extracted/data/locales/zh-Hans/uiText/controls.yml')
if os.path.exists(zp):
    y = io.open(zp, encoding='utf-8').read()
    if 'searchPlaceholder' not in y:
        y = y.replace('searchLabel:', 'searchPlaceholder: 搜索动作、按键、手柄按钮、未指派、已禁用……' + chr(10) + '  searchLabel:', 1)
        io.open(zp, 'w', encoding='utf-8').write(y)
        print('YAML_ADDED')
print('TOTAL', len(d))
