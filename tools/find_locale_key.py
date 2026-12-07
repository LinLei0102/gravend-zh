import io, re
BASE = r'D:/自制产物/Gravend 汉化'
p = BASE + '/dist/assets/index-dyHaWIeK.1207-045438.js'
import glob
cand = glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js')
p = max(cand, key=lambda f: __import__('os').path.getmtime(f))
s = io.open(p, encoding='utf-8').read()
for probe in ['gravend.locale', 'gravend.language', 'locale', 'zh-Hans']:
    i = s.find(probe)
    print(probe, 'at', i)
    if i > 0 and probe != 'locale':
        print('   ctx:', s[max(0,i-160):i+80].replace(chr(10), ' '))