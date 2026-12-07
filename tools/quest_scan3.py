# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r'D:/自制产物/Gravend 汉化'
BT = chr(96)
s = io.open(os.path.join(BASE, 'dist/assets/index-dyHaWIeK.js'), encoding='utf-8').read()
objs = []
for m in re.finditer(r'id:"([A-Za-z0-9_]+)",title:"((?:[^"\\\\]|\\\\.){1,160})",type:"([a-zA-Z]+)"', s):
    objs.append({'id': m.group(1), 'title': m.group(2), 'type': m.group(3), 'at': m.start()})
print('QUESTS', len(objs))
t = {}
for o in objs: t[o['type']] = t.get(o['type'], 0) + 1
print('TYPES', t)
def grab(seg, key, n):
    dq = re.search(key + r':"((?:[^"\\\\]|\\\\.){0,' + str(n) + r'})"', seg)
    bt = re.search(key + ':' + BT + '([^' + BT + ']{0,' + str(n) + '})' + BT, seg)
    if dq: return dq.group(1)
    if bt: return bt.group(1)
    return ''
for o in objs:
    seg = s[o['at']:o['at']+2000]
    o['description'] = grab(seg, 'description', 2000)
    o['rewards'] = grab(seg, 'rewards', 400)
    o['msgs'] = re.findall(r'msg:"((?:[^"\\\\]|\\\\.){4,220})"', seg[:1400])
    o['completionText'] = re.findall('completionText:' + BT + '([^' + BT + ']{0,900})' + BT, seg)
    o['rewardText'] = re.findall('rewardText:' + BT + '([^' + BT + ']{0,900})' + BT, seg)
io.open(os.path.join(BASE, 'data/audit/quests.json'), 'w', encoding='utf-8').write(json.dumps(objs, ensure_ascii=False, indent=1))
d = json.load(io.open(os.path.join(BASE, 'data/dom_dict2.json'), encoding='utf-8'))
low = set(k.lower() for k in d)
miss = set()
def add(txt):
    if not txt: return
    for part in re.split(r'\\n| \\| ', txt):
        p = part.strip().strip('"')
        if len(p) < 4: continue
        if re.search(r'[\u4e00-\u9fff]', p): continue
        if not re.search(r'[A-Za-z]', p): continue
        if p.lower() in low: continue
        miss.add(p)
for o in objs:
    add(o['title']); add(o['description']); add(o['rewards'])
    for x in o['msgs']: add(x)
    for x in o['completionText']: add(x)
    for x in o['rewardText']: add(x)
out = sorted(miss)
print('MISSING', len(out))
io.open(os.path.join(BASE, 'data/audit/quest_missing2.json'), 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
for x in out[:15]: print('  ', x[:100])