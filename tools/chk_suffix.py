import io, json
BASE = r'D:/自制产物/Gravend 汉化'
d = json.load(io.open(BASE + '/data/dom_dict2.json', encoding='utf-8'))
for k in ['. Copy the code or download a file for backup / transfer.',
          'Copy the code or download a file for backup / transfer.',
          'Slot', 'Slot ']:
    print(repr(k), '->', repr(d.get(k)))