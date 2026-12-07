# -*- coding: utf-8 -*-
import io, re, json, os
BASE = r'D:/自制产物/Gravend 汉化'
src = io.open(BASE + '/dist/assets/index-dyHaWIeK.js', encoding='utf-8').read()
pat = re.compile('"(src/data/locales/zh-Hans/[^"]+[.]yml)":`([^`]*)`', re.S)
blocks = pat.findall(src)
print('BLOCKS', len(blocks))
def has_cjk(s):
    return any(0x4e00 <= ord(ch) <= 0x9fff for ch in s)
total = 0
report = []
for name, body in blocks:
    cnt = 0
    for ln in body.split(chr(10)):
        if ':' not in ln:
            continue
        key, _, val = ln.partition(':')
        v = val.strip()
        if not v or v.startswith('|') or v.startswith('>'):
            continue
        if v[0].isalpha() and len(v) > 2 and not has_cjk(v):
            cnt += 1
    total += cnt
    if cnt:
        report.append((name, cnt))
report.sort(key=lambda x: -x[1])
print('UNTRANSLATED_LEAVES', total)
for name, c in report[:15]:
    print('  ', c, name)
json.dump(blocks, io.open(BASE + '/data/audit/locale_blocks.json', 'w', encoding='utf-8'), ensure_ascii=False)