# -*- coding: utf-8 -*-
import io, os, re, time, glob, shutil
BASE = r'D:/自制产物/Gravend 汉化'
DIST = BASE + '/dist'
stamp = time.strftime('%m%d-%H%M%S')
src = DIST + '/assets/index-dyHaWIeK.js'
name = 'index-dyHaWIeK.%s.js' % stamp
dst = DIST + '/assets/' + name
shutil.copyfile(src, dst)
idx = DIST + '/index.html'
h = io.open(idx, encoding='utf-8').read()
h = re.sub(r'assets/index-dyHaWIeK(?:\.\d{4}-\d{6})?\.js', 'assets/' + name, h)
io.open(idx, 'w', encoding='utf-8').write(h)
for f in glob.glob(DIST + '/assets/index-dyHaWIeK.*.js'):
    if not f.endswith(name):
        try: os.remove(f)
        except OSError: pass
print('BUNDLE', name, os.path.getsize(dst))