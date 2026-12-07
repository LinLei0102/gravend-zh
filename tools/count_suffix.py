import io
BASE = r'D:/自制产物/Gravend 汉化'
p = BASE + '/dist/assets/index-dyHaWIeK.1207-045149.js'
s = io.open(p, encoding='utf-8').read()
key = 'Copy the code or download a file'
i = -1
n = 0
while True:
    i = s.find(key, i + 1)
    if i < 0: break
    n += 1
    print('---', n, i)
    print(s[max(0, i - 120): i + 90].replace(chr(10), ' '))
print('TOTAL', n)