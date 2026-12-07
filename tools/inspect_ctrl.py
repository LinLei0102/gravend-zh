import io, os
BASE = r'D:/自制产物/Gravend 汉化'
zp = os.path.join(BASE, 'extracted/data/locales/zh-Hans/uiText/controls.yml')
y = io.open(zp, encoding='utf-8').read()
print('HAS_KEY', 'searchPlaceholder' in y)
i = y.find('searchLabel')
print('CTX', repr(y[max(0,i-80):i+60]))
