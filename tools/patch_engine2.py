p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = open(p, encoding="utf-8").read()
old_compile = 'return { re: new RegExp(t[0]), keys: t[1], zh: t[2] };'
new_compile = 'return { re: new RegExp(t[0], "i"), keys: t[1], zh: t[2] };'
assert old_compile in s
s = s.replace(old_compile, new_compile)

old_tr = '''  function translate(raw) {
    var t = raw.trim();
    if (!t || CJK.test(t)) return null;
    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }'''
new_tr = '''  var ZHFIX = [
    [/Witch Hunter/g, "女巫猎手"], [/The Nevergrave/g, "永墓"], [/Nevergrave/g, "永墓"],
    [/Wanderer/g, "旅者"], [/Thief/g, "盗贼"], [/Monk/g, "武僧"], [/Chef/g, "厨师"],
    [/Angler/g, "钓手"], [/Forester/g, "林务员"], [/Chemist/g, "化学家"], [/Carpenter/g, "木匠"],
    [/Papermaker/g, "造纸匠"], [/Scribe/g, "抄写员"], [/Farmer/g, "农夫"], [/Assassin/g, "刺客"],
    [/Wizard/g, "巫师"], [/Priest/g, "牧师"], [/Paladin/g, "圣骑士"], [/Berserker/g, "狂战士"],
    [/Bard/g, "吟游诗人"], [/Knight/g, "骑士"], [/Philosopher/g, "哲学家"], [/Determinist/g, "决定论者"],
    [/Diplomat/g, "外交官"], [/Officer/g, "军官"], [/Tailor/g, "裁缝"], [/Cleanse /g, "净化 "],
    [/Lurker/g, "潜伏者"], [/Golem/g, "魔像"]
  ];

  function zhfix(t) {
    var out = t, changed = false;
    for (var i = 0; i < ZHFIX.length; i++) {
      if (ZHFIX[i][0].test(out)) { out = out.replace(ZHFIX[i][0], ZHFIX[i][1]); changed = true; }
    }
    return changed ? out : null;
  }

  function translate(raw) {
    var t = raw.trim();
    if (!t) return null;
    if (CJK.test(t)) {
      var fx = zhfix(t);
      if (fx !== null) { stats.exact++; return fx; }
      for (var q = 0; q < compiled.length; q++) {
        var mm = compiled[q].re.exec(t);
        if (mm) { stats.template++; return fill(compiled[q].zh, compiled[q].keys, mm); }
      }
      return null;
    }
    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }'''
assert old_tr in s
s = s.replace(old_tr, new_tr)
open(p, "w", encoding="utf-8").write(s)
print("ENGINE_PATCHED")
