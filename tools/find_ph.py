import io, glob, os
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
k = 'Search actions, keys, gamepad buttons'
i = -1
n = 0
while True:
    i = s.find(k, i + 1)
    if i < 0: break
    n += 1
    print('---', n, s[max(0, i-140): i + 70].replace(chr(10), ' '))
print('TOTAL', n)