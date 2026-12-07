import io, re
p = r"D:/自制产物/Gravend 汉化/tools/dom_patch_template.js"
s = io.open(p, encoding="utf-8").read()

helper = '''
  function setTextInPlace(el, out) {
    try {
      var texts = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n;
      while ((n = w.nextNode())) texts.push(n);
      if (!texts.length) { el.appendChild(document.createTextNode(out)); return; }
      texts[0].nodeValue = out;
      for (var i = 1; i < texts.length; i++) texts[i].nodeValue = "";
    } catch (e) {}
  }

'''
s = s.replace("  function polish(s) {", helper + "  function polish(s) {", 1)

# setRich: 用占位替换替代 innerHTML 重建
s = s.replace("""  function setRich(el, out, words) {
    if (!words || !words.length) { el.textContent = out; return; }""",
"""  function setRich(el, out, words) {
    setTextInPlace(el, out); return;
    if (!words || !words.length) { el.textContent = out; return; }""")

# 容器级与提示框级的所有 textContent 写入改为原地改写
s = s.replace("""    el.innerHTML = html;
  }""", """    el.innerHTML = html;
  }""")
s = s.replace("""    el.textContent = out;
    stats.template++;""", """    setTextInPlace(el, out);
    stats.template++;""")
s = s.replace("""      var keep = title.cloneNode(true);
      var holder = document.createElement("span");
      setRich(holder, out, bw);
      el.textContent = "";
      el.appendChild(keep);
      while (holder.firstChild) el.appendChild(holder.firstChild);""",
"""      setTextInPlace(el, out);""")
s = s.replace("""    var bwm = boldWordsOf(el);
    setRich(el, out + t.slice(idx), bwm);""",
"""    setTextInPlace(el, out + t.slice(idx));""")
io.open(p, "w", encoding="utf-8").write(s)
print("PATCHED", s.count("setTextInPlace"))
