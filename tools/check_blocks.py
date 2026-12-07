# -*- coding: utf-8 -*-
import io, re
BASE = r'D:/自制产物/Gravend 汉化'
src = io.open(BASE + '/dist/assets/index-dyHaWIeK.js', encoding='utf-8').read()
pat = re.compile('"(src/data/locales/zh-Hans/[^"]+[.]yml)":`')
pos = [m.start() for m in pat.finditer(src)]
print('BLOCKS', len(pos))
bad = 0
for p in pos:
    i = src.find('`', p)
    j = src.find('`', i + 1)
    if j < 0:
        print('UNTERMINATED at', p); bad += 1; continue
    body = src[i+1:j]
    if '${' in body:
        print('DOLLAR_BRACE at', p, 'len', len(body)); bad += 1
    if body.count(chr(92)) % 2 == 1:
        print('ODD_BACKSLASH at', p, 'len', len(body)); bad += 1
print('BAD', bad)
# 找第一个语法可疑点：反引号配对数
print('BACKTICKS', src.count('`'))