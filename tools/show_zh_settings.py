import io
BASE = r'D:/自制产物/Gravend 汉化'
p = BASE + '/dist/assets/index-dyHaWIeK.1207-045149.js'
s = io.open(p, encoding='utf-8').read()
i = s.find('zh-Hans/uiText/settingsTools.yml')
print('IDX', i)
print(s[i: i + 700].replace(chr(10), ' | '))