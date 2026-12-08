# -*- coding: utf-8 -*-
import io
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()
marker = "    var nrm = normLookup(t);"
add = """    // 多句段落：逐句翻译后拼接（每句都有译文才算成功）
    if (t.indexOf(". ") > 0 && t.length < 600) {
      var parts = t.split(". ");
      if (parts.length <= 8) {
        var outs = [], allOk = true;
        for (var pi = 0; pi < parts.length; pi++) {
          var seg = parts[pi].trim();
          if (!seg) continue;
          if (!/[.;!?。]$/.test(seg)) seg += ".";
          var sz = translate(seg);
          if (!sz) { allOk = false; break; }
          outs.push(sz);
        }
        if (allOk && outs.length) return outs.join("");
      }
    }
""" + marker
assert marker in s
s = s.replace(marker, add, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("SENTENCE_FALLBACK_OK")
