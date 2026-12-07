# -*- coding: utf-8 -*-
import io, re, os, json
BASE = r'D:/自制产物/Gravend 汉化'
p = BASE + '/dist/assets/index-dyHaWIeK.js'
src = io.open(p, encoding='utf-8').read()
pat = re.compile('("src/data/locales/zh-Hans/[^"]+[.]yml)":`([^`]*)`', re.S)
cnt = {'n': 0, 'done': 0}
def repl(m):
    i = cnt['n']; cnt['n'] += 1
    f = BASE + '/data/locale/out_%d.yml' % i
    if os.path.exists(f):
        body = io.open(f, encoding='utf-8').read()
        if '`' not in body and '${' not in body:
            cnt['done'] += 1
            return '"%s":`%s`' % (m.group(1), body)
    return m.group(0)
new = pat.sub(repl, src)
io.open(p, 'w', encoding='utf-8', newline='').write(new)
print('MERGED', cnt['done'], 'of', cnt['n'], 'SIZE', len(new))