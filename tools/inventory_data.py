import io, re, glob, os, json
BASE = r'D:/自制产物/Gravend 汉化'
p = max(glob.glob(BASE + '/dist/assets/index-dyHaWIeK*.js'), key=os.path.getmtime)
s = io.open(p, encoding='utf-8').read()
# 模板字符串块（反引号）中含 YAML 字段的
blocks = re.findall(r'`([^`]{40,20000}?)`', s, re.S)
print('TEMPLATE_BLOCKS', len(blocks))
yaml_like = [b for b in blocks if re.search(r'^\s*id:', b, re.M) and re.search(r'^\s*(label|description|name):', b, re.M)]
print('YAML_DATA_BLOCKS', len(yaml_like))
def has_cjk(t):
    return any(0x4e00 <= ord(c) <= 0x9fff for c in t)
labels = set(); descs = 0
for b in yaml_like:
    for m in re.finditer(r'^\s*label: (.+)$', b, re.M):
        v = m.group(1).strip().strip('\'"')
        if v and not has_cjk(v): labels.add(v)
    descs += len(re.findall(r'^\s*description:', b, re.M))
print('LABELS_EN', len(labels), 'DESC_FIELDS', descs)
print(sorted(labels)[:15])