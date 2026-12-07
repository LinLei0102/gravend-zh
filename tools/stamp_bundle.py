# -*- coding: utf-8 -*-
import io, os, re, time, glob, shutil
BASE = r'D:/自制产物/Gravend 汉化'
DIST = BASE + '/dist'
stamp = time.strftime('%m%d-%H%M%S')
src = DIST + '/assets/index-dyHaWIeK.js'
s = io.open(src, encoding='utf-8').read()
if 'window.__bundleStamp' not in s:
    s += chr(10) + ';window.__bundleStamp="' + stamp + '";' + chr(10)
else:
    s = re.sub(r'window[.]__bundleStamp="[^"]*"', 'window.__bundleStamp="' + stamp + '"', s)
io.open(src, 'w', encoding='utf-8', newline='').write(s)
name = 'index-dyHaWIeK.%s.js' % stamp
shutil.copyfile(src, DIST + '/assets/' + name)
idx = DIST + '/index.html'
h = io.open(idx, encoding='utf-8').read()
h = re.sub(r'assets/index-dyHaWIeK[.0-9-]*[.]js', 'assets/' + name, h)
io.open(idx, 'w', encoding='utf-8').write(h)
for f in glob.glob(DIST + '/assets/index-dyHaWIeK.*.js'):
    if not f.endswith(name):
        try: os.remove(f)
        except OSError: pass
print('STAMPED', name, os.path.getsize(DIST + '/assets/' + name))