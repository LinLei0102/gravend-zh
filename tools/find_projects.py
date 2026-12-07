import io, re, glob, os
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
for probe in ['Watchtower', 'Pillbox']:
    i = s.find(probe)
    print(probe, i)
    print('  ', s[max(0,i-200):i+200].replace(chr(10),' '))