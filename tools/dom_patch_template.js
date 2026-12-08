/* Gravend 中文补丁：对话/界面正文 DOM 兜底层
 * 引擎的 zh-Hans 覆盖只允许 topics:[{id,label}]，对话正文没有覆盖通道。
 * 用精确整串 + 占位符模板两级匹配，在 DOM 文本节点上替换。
 * 只在 gravend.locale === "zh-Hans" 时生效。
 *
 * 防死循环/防打架：
 *  - WeakMap 记录「上次翻译的原文」，React 写回同一英文时不再重复替换
 *  - WeakSet 记录已遍历过的元素，避免同一子树被反复全量扫描
 *  - MutationObserver 合并到 requestAnimationFrame，单帧最多处理 400 个节点
 */
window.__zhPatchVersion = "__BUILD__";
try { console.log("[zh-patch] " + window.__zhPatchVersion + " loaded @ " + location.port); } catch (e) {}
(function () {
  var KEY = "gravend.locale";
  try {
    if (window.localStorage.getItem("gravend.zh.disabled") === "1") { window.__zhMode = "off"; return; }
  } catch (e) {}
  try {
    var mode = "native";
    try { mode = window.localStorage.getItem("gravend.zh.mode") || "native"; } catch (e) {}
    var NO_LOCALE = false;
    try { NO_LOCALE = window.localStorage.getItem("zh.k.locale") === "1"; } catch (e) {}
    if (mode === "native" && !NO_LOCALE) { try { window.localStorage.setItem(KEY, "zh-Hans"); } catch (e) {} }
    var loc = window.localStorage.getItem(KEY);
    if (mode === "native" && loc !== "zh-Hans") return;
    if (window.localStorage.getItem("gravend.zh.domoff") === "1") { window.__zhMode = "locale-only"; return; }
    window.__zhMode = mode;
  } catch (e) { return; }

  var EXACT = __EXACT__;
  var TEMPLATES = __TEMPLATES__;

  var CJK = /[\u4e00-\u9fff]/; // CJKSPACE guard
  var stats = { exact: 0, template: 0, nodes: 0, skipped: 0, misses: [] };
  var NO_WRITE = false;
  try { NO_WRITE = localStorage.getItem("zh.k.write") === "1"; } catch (e) {}
  var NO_HOOK = false;
  try { NO_HOOK = localStorage.getItem("zh.k.hook") === "1"; } catch (e) {}

  var ROOTS = [];
  var moHandler = null;
  function scanShadows(root) {
    var els;
    try { els = root.querySelectorAll ? root.querySelectorAll("*") : []; } catch (e) { return; }
    for (var i = 0; i < els.length; i++) {
      var sr = els[i].shadowRoot;
      if (sr) registerRoot(sr);
    }
  }
  function registerRoot(r) {
    if (!r || ROOTS.indexOf(r) >= 0) return false;
    ROOTS.push(r);
    scanShadows(r);
    if (moHandler) {
      try { new MutationObserver(moHandler).observe(r, { childList: true, subtree: true, characterData: true }); } catch (e) {}
    }
    return true;
  }
  try {
    var _attachShadow = Element.prototype.attachShadow;
    Element.prototype.attachShadow = function () {
      var sr = _attachShadow.apply(this, arguments);
      try { if (registerRoot(sr)) { push(this); schedule(); } } catch (e) {}
      return sr;
    };
  } catch (e) {}

  window.__zhDump = function () { return stats.misses.slice(0, 40); };
  window.__zhTranslate = translate;
  window.__zhHas = function (k) { return Object.prototype.hasOwnProperty.call(EXACT, k); };
  window.__zhKeysLike = function (frag) { var r = []; for (var k in EXACT) { if (k.indexOf(frag) >= 0) r.push(k.slice(0, 90)); if (r.length > 5) break; } return r; };
  window.__zhGrab = function (text) {
    var out = [];
    var all = document.querySelectorAll("span,div,p,strong");
    for (var i = 0; i < all.length && out.length < 3; i++) {
      var el = all[i];
      if (el.children.length > 4) continue;
      var t = el.textContent || "";
      if (t.indexOf(text) < 0 || t.length > 120) continue;
      out.push({
        tag: el.tagName.toLowerCase(),
        cls: (typeof el.className === "string" ? el.className : "").slice(0, 60),
        text: t.slice(0, 60),
        kids: el.childNodes.length,
        parentCls: (el.parentElement && typeof el.parentElement.className === "string" ? el.parentElement.className : "").slice(0, 60)
      });
    }
    return out;
  };
  window.__zhWhy = function (s) {
    var t = String(s || "").trim();
    var tc = t.replace(/\s+/g, " ");
    var r = { len: t.length, cjk: CJK.test(t), exact: EXACT[t] !== undefined,
              lower: LOWER[t.toLowerCase()] !== undefined,
              norm: NORM2[norm(t)] !== undefined, tpl: -1, tplCol: -1 };
    for (var i = 0; i < compiled.length; i++) { if (compiled[i].re.exec(t)) { r.tpl = i; break; } }
    if (tc !== t) { for (var j = 0; j < compiled.length; j++) { if (compiled[j].re.exec(tc)) { r.tplCol = j; break; } } }
    r.out = translate(t);
    return r;
  };
  window.__zhMissed = function (limit) {
    var lim = limit || 8, out = [], nodes = allTextNodes();
    for (var qi = 0; qi < nodes.length && out.length < lim; qi++) {
      var n = nodes[qi];
      var v = (n.nodeValue || "").trim();
      if (!v || !/[A-Za-z]{2,}/.test(v)) continue;
      var tr = translate(v);
      if (tr && tr !== v) out.push({ text: v.slice(0, 60), would: String(tr).slice(0, 40) });
    }
    return { pending: out.length, samples: out };
  };
  window.__zhForce = function () {
    var changed = 0, seen = 0, nodes = allTextNodes();
    for (var qi = 0; qi < nodes.length; qi++) {
      var n = nodes[qi];
      seen++;
      var before = n.nodeValue;
      try { swapText(n); } catch (e) {}
      if (n.nodeValue !== before) changed++;
    }
    return { scanned: seen, changed: changed };
  };
  window.__zhMixed = function (el) { mixedPass(el); };
  window.__zhGeneric = function (el) { genericPass(el); };
  window.__zhTipDump = function () {
    var out = [];
    var list = document.querySelectorAll(TIP_SEL);
    for (var i = 0; i < list.length && i < 5; i++) out.push(list[i].outerHTML.slice(0, 900));
    return out;
  };
  window.__zhPatchStats = stats;

  var compiled = TEMPLATES.map(function (t) {
    return { re: new RegExp(t[0], "i"), keys: t[1], zh: t[2] };
  });

  var lastSource = new WeakMap();
  var walked = new WeakSet();
  var tries = new WeakMap();

  function fill(zh, keys, m) {
    var out = zh;
    for (var i = 0; i < keys.length; i++) {
      out = out.split("{" + keys[i] + "}").join(m[i + 1]);
    }
    return out;
  }

  function norm(s) {
    return s.replace(/[\u2010-\u2015\u2212]/g, "-")
      .replace(/[\u00a0\u2007\u202f]/g, " ")
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[\u201c\u201d]/g, '"')
      .replace(/\s+/g, " ").trim();
  }
  var NORM2 = {};
  for (var n2k in EXACT) {
    if (n2k.length > 12) {
      var v2 = norm(n2k);
      if (!(v2 in NORM2)) NORM2[v2] = EXACT[n2k];
    }
  }
  var NORM = {};
  for (var nk in EXACT) { if (nk.length > 20) { NORM[nk.replace(/\s+/g, " ").trim()] = EXACT[nk]; } }
  var LOWER = {};
  for (var lk in EXACT) { if (!(lk.toLowerCase() in LOWER)) LOWER[lk.toLowerCase()] = EXACT[lk]; }

  var ZHFIX = [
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
    if (changed) { out = out.replace(/[\u4e00-\u9fff] +[\u4e00-\u9fff]/g, function (m) { return m.replace(/ /g, ""); }); }
    return changed ? out : null;
  }

  var WORDMAP = { DMG: "伤害", STR: "力量", STA: "耐力", MAG: "魔力", AGI: "敏捷", DEF: "防御", MDEF: "魔法防御", HP: "生命", MP: "魔力" };
  function words(t) {
    return t.replace(/[A-Z]{2,4}/g, function (m) { return WORDMAP[m] || m; });
  }

  function fillWith(c, m) {
    var vals = [m[0]];
    for (var i = 1; i < m.length; i++) {
      var g = m[i];
      var gl = EXACT[g.trim()] || LOWER[g.trim().toLowerCase()];
      if (gl === undefined && g.trim().length <= 40) {
        var gd = (window.__zhDepth || 0);
        if (gd < 3) {
          try { window.__zhDepth = gd + 1; gl = translate(g.trim()) || undefined; } finally { window.__zhDepth = gd; }
        }
      }
      vals.push(gl !== undefined ? gl : g);
    }
    return words(fill(c.zh, c.keys, vals));
  }

  var STATS = /\b(DMG|STR|STA|MAG|AGI|MDEF|DEF|HP|MP)\b/g;
  function isFormula(t) {
    if (t.length > 80) return false;
    if (!/[=\u00d7+\-*/^]/.test(t)) return false;          // 必须含运算符
    if (!/^[A-Za-z0-9 \u00d7+\-=*/^().,]+$/.test(t)) return false;
    if ((t.match(/[A-Za-z]/g) || []).length > 16) return false; // 不能是整句
    var m = t.match(STATS);
    return !!(m && m.length >= 2);
  }

  var REV = [
    ["魔法防御", "MDEF"], ["魔法闪避", "MEVA"], ["魔力值", "MP"], ["力量", "STR"], ["魔力", "MAG"],
    ["耐力", "STA"], ["敏捷", "AGI"], ["防御", "DEF"], ["闪避", "EVA"], ["生命值", "HP"], ["生命", "HP"]
  ];

  function reverse(t) {
    var out = t;
    for (var i = 0; i < REV.length; i++) out = out.split(REV[i][0]).join(REV[i][1]);
    return out;
  }

  var LOG_RULES = [
    [/(\d+) cards shown/gi, "$1 张卡牌"],    [/(\d+) card shown/gi, "$1 张卡牌"],
    [/Cosmic Vault \((\d+)% of sealed gear\)/gi, "宇宙金库（封印装备的 $1%）"],    [/AP cost increases by (\d+)%.*?every (\d+) (.+?) 魔像 you own \((.+?), \+([\d.]+k?%)\)\./gi, "AP 费用每拥有 $2 个$3魔像增加 $1%（当前 $4，+$5）。"],    [/you own \((.+?)\)\./gi, "你所拥有的（$1）。"],    [/([\d.]+k?) (AP|items|Plancks|Reality)\/hr\b/g, "$1 $2/小时"],
    [/Baseline Tier (\d+) \(([^()]*?) kills\)\./gi, "基准 $1 阶（$2 次击杀）。"],    [/(.+?) from your inventory, severed at Depth (-?\d+)\./gi, "$1（来自你的背包），于深度 $2 处被割断。"],    [/(.+?) from the Cosmic Vault, severed at Depth (-?\d+)\./gi, "$1（来自宇宙金库），于深度 $2 处被割断。"],    [/Your (.+?) weakens the foe.s defenses \((.+?) → (.+?)\)\./gi, "你的$1削弱敌人防御（$2 → $3）。"],    [/The enemy takes (.+?) damage!/gi, "敌人受到 $1 点伤害！"],    [/\(Offline catchup\) Suppressed (\d+) combat log lines\./gi, "（离线补算）已省略 $1 条战斗日志。"],    [/You resist the trap: (.+)!/gi, "你抵抗了陷阱：$1！"],
    [/Your (.+?) slows the foe \((.+?)s → (.+?)s\)\./gi, "你的$1使敌人减速（$2 秒 → $3 秒）。"],    [/Your (.+?) weakens the foe\\x27s defenses \((.+?) → (.+?)\)\./gi, "你的$1削弱敌人防御（$2 → $3）。"],    [/Shakedown: You shake loose (.+?) gold from the enemy\./gi, "搜刮：你从敌人身上抖落 $1 金币。"],    [/The enemy takes (.+?) damage!/gi, "敌人受到 $1 点伤害！"],    [/\(Offline catchup\) Suppressed (\\d+) combat log lines\./gi, "（离线追赶）已折叠 $1 条战斗日志。"],    [/You resist the trap: (.+)!/gi, "你抵抗了陷阱：$1！"],    [/You resist (.+)!/gi, "你抵抗了：$1！"],    [/You slip through the world to (.+?)\./gi, "你滑过世界，抵达 $1。"],    [/^(.+?): you escaped\.?$/i, "$1：你逃脱了。"],    [/(.+?) from your inventory, severed at Depth (-?\\d+)\./gi, "$1（来自你的背包），于深度 $2 处被割断。"],    [/(.+?) from the Cosmic Vault, severed at Depth (-?\\d+)\./gi, "$1（来自宇宙金库），于深度 $2 处被割断。"],    [/Baseline Tier (\\d+) \\((.+?) kills\\)\./gi, "基准 $1 阶（$2 次击杀）。"],
    [/^Your wandering adds \+?(\d+(?:\.\d+)?) damage\.?$/i, "你的游荡额外造成 +$1 点伤害。"],
    [/^You hit (.+?) for (\d+(?:\.\d+)?) damage\.?$/i, "你击中$1，造成 $2 点伤害。"],
    [/^(.+?) hits you for (\d+(?:\.\d+)?) damage\.?$/i, "$1 击中你，造成 $2 点伤害。"],
    [/^You attack (.+?) for (\d+(?:\.\d+)?) damage\.?$/i, "你攻击$1，造成 $2 点伤害。"],
    [/^You take (\d+(?:\.\d+)?) damage\.?$/i, "你受到 $1 点伤害。"],
    [/^(.+?) dies\.?$/i, "$1 死去了。"],
    [/^You strike (?:the )?(.+?) with iron resolve and brace yourself\.?$/i, "你以铁一般的决心击中$1，并稳住身形。"],
    [/^You strike (?:the )?(.+?)\.?$/i, "你击中了$1。"],
    [/^You gain (\d+(?:\.\d+)?) XP\.?$/i, "你获得 $1 点经验。"],
    [/^Level up!$/i, "升级了！"]
  ];
  // —— 技能/状态描述：英文骨架（可夹杂已译中文词）→ 中文 ——
  var ABIL_RULES = [
    [/(\d+(?:\.\d+)?)-second cooldown\.?/gi, "$1 秒冷却。"],    [/(\d+)-minute cooldown\.?/gi, "$1 分钟冷却。"],    [/(\d+) minute cooldown\.?/gi, "$1 分钟冷却。"],    [/Requires proving your (.+?) and having (\d+) combat golems\./gi, "需要证明你的$1，且战斗魔像数为 $2。"],    [/Instantly finish off any enemy, including (.+?), if they have (\d+)% or less of their max (.+?) remaining\./gi, "若敌人的$3不高于其上限的 $2%，立即将其击杀（包括$1）。"],    [/Instantly finish off an? non-(.+?) enemy if they have (\d+)% or less of their max (.+?) remaining\./gi, "若非$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],    [/Instantly finish off an? (.+?) enemy if they have (\d+)% or less of their max (.+?) remaining\./gi, "若$1敌人的$3不高于其上限的 $2%，立即将其击杀。"],    [/Awards (\d+) (.+?) Tokens?\.?/gi, "获得 $1 枚$2代币。"],    [/Deal damage equal to (\d+(?:\.\d+)?)% of your (STR|AGI|MAG|DEF|STA|MDEF|HP|MP|EVA)\.?/gi, "造成相当于你 $2 的 $1% 伤害。"],    [/Deal (\d+(?:\.\d+)?)% of your (STR|AGI|MAG|DEF|STA)\.?/gi, "造成你 $2 的 $1% 伤害"],    [/Deal damage equal to (.+?)\./gi, "造成相当于$1的伤害。"],    [/Deal (\d+) flat damage/gi, "造成 $1 点固定伤害"],    [/Become an? ([A-Za-z ]{3,20})\./gi, "化身为$1。"],    [/and apply ([A-Za-z ]+?) to the enemy for (\d+) seconds/gi, "并对敌人施加$1，持续 $2 秒"],    [/apply ([A-Za-z ]+?) for (\d+) seconds/gi, "施加$1，持续 $2 秒"],    [/reduced by enemy DEF/gi, "再减去敌人防御"],    [/then gain ([A-Za-z ]+?)\./gi, "随后获得$1。"],    [/stunning the enemy for (\d+) seconds/gi, "使敌人眩晕 $1 秒"],    [/stunning the enemy/gi, "使敌人眩晕"],    [/Recover (\d+)% of your max (HP|MP)/gi, "恢复你 $1% 的最大 $2"],    [/Restore your MP to full/gi, "将 MP 回满"],    [/Spend (\d+)% of your max (HP|MP)/gi, "消耗你 $1% 的最大 $2"],    [/Spend (\d+) (MP|gold)/gi, "消耗 $1 点 $2"],    [/Costs (\d+) Power/gi, "消耗 $1 点能量"],    [/Instantly slays the enemy/gi, "立即击杀敌人"],    [/Cannot be used on Lurkers/gi, "无法对潜行者使用"],    [/Cannot be used in combat/gi, "战斗中无法使用"],    [/Only usable on ([A-Za-z ]+?) tiles/gi, "仅可在$1地块使用"],    [/Requires at least (\d+) kill/gi, "需要至少 $1 次击杀"],    [/Requires a mining tile/gi, "需要矿场地块"],    [/Wanderer only/gi, "仅限旅者"],    [/^([A-Za-z\u4e00-\u9fff ]{3,20}) Only:/i, "仅限$1："],    [/Usable only in combat,? (?:and )?only in dungeons\.?/gi, "仅战斗中、仅地牢内可用。"],    [/Usable only in combat\.?/gi, "仅战斗中可用。"],    [/Usable anytime\.?/gi, "随时可用。"],    [/Usable only on (.+?)\./gi, "仅在$1可用。"],    [/Ignores enemy defen[cs]e\.?/gi, "无视敌人防御。"],    [/ignoring enemy (?:DEF|defen[cs]e)/gi, "无视敌人防御"],    [/Ignores DEF\.?/gi, "无视防御。"],    [/Requires ([A-Za-z ]+?) to be unlocked\.?/gi, "需要已解锁$1。"],    [/Requires power\.?/gi, "需要电力。"],    [/ Costs (\d+) MP\.?/gi, " 消耗 $1 点 MP。"],    [/No cooldown\.?/gi, "无冷却。"],
  ];
  function abilityZh(t) {
    if (!/(cooldown|Usable|Awards|Requires|Only:|finish off)/i.test(t)) return null;
    var x = t, hit = false;
    for (var i = 0; i < ABIL_RULES.length; i++) {
      var before = x;
      x = x.replace(ABIL_RULES[i][0], ABIL_RULES[i][1]);
      if (x !== before) hit = true;
    }
    if (!hit) return null;
    x = x.replace(/([\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])/g, "$1");
    x = x.replace(/\s+([，。：；])/g, "$1");
    return x;
  }

  function normLookup(t) {
    var v = t.replace(/\s+/g, " ").trim();
    var w = v.replace(/\.(?=[A-Z])/g, ". ");
    var cands = [v, w, v.replace(/\.$/, ""), w.replace(/\.$/, "")];
    for (var i = 0; i < cands.length; i++) {
      var c = cands[i];
      var hit = EXACT[c] || LOWER[c.toLowerCase()];
      if (hit) { stats.exact++; return hit; }
    }
    return null;
  }
  function translate(raw) {
    var t = raw.trim();
    if (!t) return null;
    // 游戏名：任意大小写、任意上下文统一为「墓终」
    if (/^gravend$/i.test(t) || /^gravened$/i.test(t)) { stats.exact++; return "墓终"; }
    for (var li = 0; li < LOG_RULES.length; li++) {
      var lm = LOG_RULES[li][0].exec(t);
      if (lm) {
        var lz = LOG_RULES[li][1].replace(/\$(\d)/g, function (_, d) { return lm[+d] || ""; });
        stats.template++;
        return lz;
      }
    }
    // 「你有 + 英文」的半译态
    var yh = t.match(/^你有\s*([A-Z][\s\S]*)$/);
    if (yh) { var yhr = translate(yh[1]); if (yhr) return "你" + yhr; }
    // 多句段落：逐句翻译后拼接（每句都有译文才算成功）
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
    var nrm = normLookup(t);
    if (nrm) return nrm;
    if (/^[.。]\s+/.test(t)) {
      var lead = t.charAt(0) === "." ? "。" : "。";
      var rest0 = t.replace(/^[.。]\s+/, "");
      var r1 = EXACT[rest0] || LOWER[rest0.toLowerCase()] || translate(rest0);
      if (r1) { stats.template++; return lead + r1; }
    }
    if (/。$/.test(t)) {
      var pt = translate(t.slice(0, -1) + ".");
      if (pt) return pt.replace(/\.$/, "。");
    }
    if (/[→⇒⟶➔➜⭢]|->|\u00a0|\u200b/.test(t)) {
      var nt = t.replace(/[⇒⟶➔➜⭢]/g, "→").replace(/\s*-+>\s*/g, "→")
                  .replace(/\s*→\s*/g, " → ").replace(/[\u00a0\u200b]/g, " ")
                  .replace(/\s+/g, " ");
      if (nt !== t) {
        var pn = translate(nt);
        if (pn) return pn;
        if (nt.indexOf("→") >= 0) {
          var p2 = EXACT[nt] || EXACT[nt.replace(/\s+/g, " ")];
          if (p2) return p2;
        }
      }
    }
    if (/^Formula:\s+\S/.test(t)) return "公式：" + words(t.replace(/^Formula:\s+/, ""));
    if (/^vs\s+(?=[\s\S]*[\u4e00-\u9fff])/i.test(t)) return "对比 " + t.replace(/^vs\s+/i, "");
    var br = t.match(/^\[([^\[\]]{1,80})\]$/);
    if (br) {
      var segsB = br[1].split("|"), outB = [], hitB = false;
      for (var bi = 0; bi < segsB.length; bi++) {
        var toks = segsB[bi].trim().split(/,\s*/), outT = [];
        for (var ti = 0; ti < toks.length; ti++) {
          var w0 = toks[ti].trim();
          var h0 = EXACT[w0] || LOWER[w0.toLowerCase()];
          if (h0) { outT.push(h0); hitB = true; } else { outT.push(w0); }
        }
        outB.push(outT.join("、"));
      }
      if (hitB) return "[" + outB.join(" | ") + "]";
    }
    if (/^Need\s*·\s*\S/.test(t)) return "需要 · " + t.replace(/^Need\s*·\s*/, "");
    var mx = t.match(/^(.*\S)\s+x(\d+)$/);
    if (mx) {
      var mbase = translate(mx[1]);
      if (mbase) return mbase + " ×" + mx[2];
    }
    if (/^You found:\s*\S/.test(t)) return "你发现了：" + t.replace(/^You found:\s*/, "").replace(/,\s*/g, "、");
    if (/[;’“”…]|,\s/.test(t)) {
      var pvs = [
        t.replace(/;\s*/g, ", ").replace(/\s+/g, " "),
        t.replace(/,\s*/g, "; ").replace(/\s+/g, " "),
        t.replace(/[’]/g, "'").replace(/[“”]/g, '"'),
        t.replace(/\.\.\./g, "…"),
        t.replace(/…/g, "...")
      ];
      for (var pvi = 0; pvi < pvs.length; pvi++) {
        if (pvs[pvi] === t) continue;
        var pvh = EXACT[pvs[pvi]];
        if (pvh !== undefined) { stats.exact++; return pvh; }
      }
    }
    var glab0 = t.match(/^([A-Z][A-Za-z0-9 ,'\/()\-]{2,30}):$/);
    if (glab0) {
      var g0 = EXACT[glab0[1]] || EXACT[glab0[1] + ":"];
      if (g0) { stats.template++; return g0.replace(/[：:]$/, "") + "："; }
    }
    var skRe = /(被动技能|技能|进行中)\s*[:：]\s*([^(（]+?)\s*[(（]\s*(\d[\d.,]*\s*k?)\s*(?:行动点|AP)\s*[)）]/g;
    if (skRe.test(t)) {
      skRe.lastIndex = 0;
      var skOut = t.replace(skRe, function (all, lab, nm, num) {
        var z = EXACT[nm.trim()] || translate(nm.trim()) || nm.trim();
        if (/[A-Za-z]{3,}/.test(z)) z = nm.trim();
        return lab + "：" + z + "（" + String(num).trim() + " 行动点）";
      });
      if (skOut !== t) { stats.template++; return skOut; }
    }
    // "Golem (Job)"：括号内职业名也要译
    var mg = t.match(/^Golems? \((.+?)\)$/i);
    if (mg) { var mz = EXACT[mg[1]] || LOWER[mg[1].toLowerCase()] || mg[1]; return "魔像（" + mz + "）"; }
    // 通用：任意形态的 "(on penetration)" 标签
    if (/\(on penetration\)/i.test(t)) {
      var mp3 = t.match(/^(.*?)\s*\(on penetration\)\s*[:：]?\s*(.*)$/i);
      if (mp3) {
        var nm3 = mp3[1].trim();
        var z3 = nm3 ? (EXACT[nm3] || LOWER[nm3.toLowerCase()] || nm3) : "";
        stats.template++;
        return (z3 ? z3 + "（穿透时）" : "（穿透时）") + (mp3[2] ? "：" + mp3[2] : "");
      }
    }
    // 已被语言包译成中文名的情形："旅者 (on penetration): +8"
    var ezA = EXACT[t] || LOWER[t.toLowerCase()];
    if (ezA) { stats.exact++; return ezA; }
    var az = abilityZh(t);
    if (az) { stats.template++; return az; }
    var mpen2 = t.match(/^([\u4e00-\u9fff]{1,12})\s*\(on penetration\)\s*[:：]\s*(.+)$/i);
    if (mpen2) { stats.template++; return mpen2[1] + "（穿透时）：" + mpen2[2]; }
    var mpen = t.match(/^([A-Za-z][\w' ]{2,20})\s*\(on penetration\)\s*[:：]\s*(.+)$/i);
    if (mpen) {
      var jz = EXACT[mpen[1].trim()] || mpen[1].trim();
      stats.template++; return jz + "（穿透时）：" + mpen[2];
    }
    var mdur = t.match(/^(\d+(?:[.,]\d+)?)\s*s$/i);
    if (mdur) { stats.template++; return mdur[1] + " 秒"; }
    var mleft = t.match(/^(\d+(?:\.\d+)?\s*%)\s*[-–—·•]?\s*(.+?)\s*left\.?$/i);
    if (mleft && /[\u4e00-\u9fff]/.test(mleft[2])) { stats.template++; return mleft[1] + " · 剩余 " + mleft[2]; }
    var mp = t.match(/^(\d+(?:\.\d+)?)\s*%\s*\D?\s*(\d+(?:\.\d+)?)\s*s\s*left\.?$/i);
    if (mp) { stats.template++; return mp[1] + "% · 剩余 " + mp[2] + " 秒"; }
    var ml2 = t.match(/^(\d+(?:\.\d+)?)\s*s\s*left\.?$/i);
    if (ml2) { stats.template++; return "剩余 " + ml2[1] + " 秒"; }
    if (/[\u00b7\u2022\u2219\u22c5\u30fb\u25e6\u25cf\u2027]/.test(t)) {
      var segs0 = t.split(/\s*[\u00b7\u2022\u2219\u22c5\u30fb\u25e6\u25cf\u2027]\s*/), out0 = [], ok0 = 0;
      for (var s0 = 0; s0 < segs0.length; s0++) {
        var g0 = segs0[s0].trim();
        var v0 = EXACT[g0] || LOWER[g0.toLowerCase()] || translate(g0);
        if (v0 && v0 !== g0 && !/[A-Za-z]{3,}/.test(v0)) { out0.push(v0); ok0++; } else { out0.push(g0); }
      }
      if (ok0 > 0) { stats.template++; return out0.join(" · "); }
    }
    var glab = t.match(/^([A-Z][A-Za-z0-9 ,'\/()\-]{2,30}):\s*(\S[\s\S]*)$/);
    if (glab) {
      var glz = EXACT[glab[1]] || translate(glab[1]);
      if (glz && glz !== glab[1]) { stats.template++; return glz + "：" + glab[2]; }
    }
    if (CJK.test(t)) {
      var e0 = t.match(/^([\u4e00-\u9fff][\u4e00-\u9fff\s]{0,10})[：:]\s*(\S[\s\S]*)$/);
      if (e0) {
        var ez = EXACT[e0[2]] || LOWER[e0[2].toLowerCase()] || translate(e0[2]);
        if (ez && ez !== e0[2] && !/[A-Za-z]{3,}/.test(ez)) {
          stats.template++; return e0[1].trim() + "：" + ez;
        }
      }
      for (var mq0 = 0; mq0 < compiled.length; mq0++) {
        var mm0 = compiled[mq0].re.exec(t);
        if (mm0) { stats.template++; return fillWith(compiled[mq0], mm0); }
      }
      var fx = zhfix(t);
      if (fx !== null) { stats.exact++; return fx; }

      if (t.indexOf(", ") >= 0) {
        var parts = t.split(", "), outs2 = [], hit = 0;
        for (var pi = 0; pi < parts.length; pi++) {
          var seg2 = parts[pi].trim();
          var lz = seg2.match(/^([\u4e00-\u9fff]{1,8})[:：]\s*(.+)$/);
          if (lz) {
            var lv = EXACT[lz[2].trim()] || LOWER[lz[2].trim().toLowerCase()];
            if (lv) { outs2.push(lz[1] + "：" + lv); hit++; continue; }
          }
          var pv = EXACT[seg2] || LOWER[seg2.toLowerCase()] || translate(seg2);
          if (pv && !/[A-Za-z]{3,}/.test(pv)) { outs2.push(pv); hit++; } else { outs2.push(seg2); }
        }
        if (hit >= 1) { stats.template++; return outs2.join("、").replace(/([\u4e00-\u9fff])[:：]\s*/g, "$1："); }
      }
      var ml = t.match(/^([A-Z][A-Za-z0-9 ,'\/()\-]{3,44}):\s*(\S[\s\S]*)$/);
      if (ml && /[\u4e00-\u9fff]/.test(ml[2])) {
        var hz = EXACT[ml[1]] || translate(ml[1]);
        if (hz && hz !== ml[1]) { stats.template++; return hz + "：" + ml[2].replace(/,\s*/g, "、"); }
      }
      var ms = t.match(/^([\u4e00-\u9fff][\u4e00-\u9fff\w ]{0,10})[：:]\s*([A-Za-z][A-Za-z0-9 '\-]{1,40})$/);
      if (ms) {
        var svz = EXACT[ms[2]] || LOWER[ms[2].toLowerCase()] || translate(ms[2]);
        if (svz && svz !== ms[2] && !/[A-Za-z]{3,}/.test(svz)) { stats.template++; return ms[1] + "：" + svz; }
      }
      var mi = t.match(/^Import a save into (.{1,20}?)\.?\s*(Upload a file or paste a code below\.?)?$/);
      if (mi) {
        var slot = mi[1].trim();
        var tail = mi[2] ? "上传文件，或在下方粘贴代码。" : "";
        stats.template++; return "将存档导入到" + slot + "。" + tail;
      }
      var mt = t.match(/^([\s\S]{1,40}?[。.：:]\s*)([A-Z][A-Za-z][\s\S]{10,})$/);
      if (mt) {
        var hc = (mt[1].match(/[\u4e00-\u9fff]/g) || []).length;
        var hl = (mt[1].match(/[A-Za-z]/g) || []).length;
        if (hl > hc) mt = null;
      }
      if (mt) {
        var tv = translate(mt[2]);
        if (tv) {
          var head = mt[1]
            .replace(/([\u4e00-\u9fff])\s*[:：]\s*/g, "$1：")
            .replace(/(\d)\s*[.。]\s*$/, "$1。")
            .replace(/%\s*[.。]\s*$/, "%。")
            .replace(/([\u4e00-\u9fff])([:：])\s*$/, "$1：");
          stats.template++; return head + tv;
        }
      }
      if (/[\u00b7\u2022\u2219\u22c5\u30fb\u25e6\u25cf\u2027]/.test(t)) {
        var segs = t.split(/\s*[\u00b7\u2022\u2219\u22c5\u30fb\u25e6\u25cf\u2027]\s*/), outs = [], chg = false;
        for (var si = 0; si < segs.length; si++) {
          var sg = segs[si].trim();
          var sm = sg.match(/^([\u4e00-\u9fff\s]{1,8})[:：]\s*(\S.*)$/);
          if (sm) {
            var sv = translate(sm[2].trim());
            if (sv) { outs.push(sm[1] + "：" + sv); chg = true; continue; }
          }
          var sgv = EXACT[sg] || LOWER[sg.toLowerCase()] || translate(sg);
          if (sgv && sgv !== sg && !/[A-Za-z]{3,}/.test(sgv)) { outs.push(sgv); chg = true; }
          else outs.push(sg);
        }
        if (chg) { stats.template++; return outs.join(" · "); }
      }
      var lab = t.match(/^([\u4e00-\u9fff\s·、]{1,8})[:：]\s*(\S.*)$/);
      if (lab) {
        var rest = translate(lab[2]);
        if (rest) { stats.template++; return lab[1] + "：" + rest; }
      }
      var rv = reverse(t);
      if (rv !== t) {
        var rh = EXACT[rv.trim()] || NORM2[norm(rv)] || LOWER[rv.trim().toLowerCase()];
        if (rh !== undefined) { stats.exact++; return rh; }
      }
      // 中文名词夹在英文句式里：直接用原串跑模板（占位符可捕获中文词）
      for (var mq = 0; mq < compiled.length; mq++) {
        var tq = t.replace(/[’‘]/g, "'").replace(/[“”]/g, '"');
        var mm = compiled[mq].re.exec(tq);
        if (mm) { stats.template++; return fillWith(compiled[mq], mm); }
      }
      for (var q = 0; q < compiled.length; q++) {
        var mm = compiled[q].re.exec(t);
        if (mm) { stats.template++; return fillWith(compiled[q], mm); }
      }
      var tk = t.replace(/^Unlock\b\s*/g, "解锁 ")
                .replace(/\(Owned:\s*/g, "（已拥有：").replace(/\bOwned:\s*/g, "已拥有：")
                .replace(/,\s*Current:\s*/g, "，当前：").replace(/\bCurrent:\s*/g, "当前：")
                .replace(/\bFuel:\s*/g, "燃料：").replace(/\bSelected:\s*/g, "已选：")
                .replace(/\bDrops:\s*/g, "掉落：").replace(/\bDrop:\s*/g, "掉落：")
                .replace(/\bSpeed:\s*/g, "速度：")
                .replace(/\bNeed:\s*/g, "需要：")
                .replace(/\bProgress:\s*/g, "进度：")
                .replace(/\bTier\s+(\d+)/g, "层级 $1")
                .replace(/\(need ([\d.]+k?) more\)/gi, "（还需 $1）")
                .replace(/([\u4e00-\u9fff])[:：](?=\s*$)/, "$1：")
                .replace(/(\d+)\s*h\b/g, "$1 小时")
                .replace(/(\d+)\s*s\b/g, "$1 秒")
                .replace(/\bAbilities\s*[:：]/g, "能力：")
                .replace(/\bMax\b/g, "上限")
                .replace(/(PP|HP|MP|AP)Max/g, "$1 · 上限")
                .replace(/Max(?=\s*\d)/g, "上限 ")
                .replace(/([\u4e00-\u9fff])(UNOWNED|OWNED|LOCKED|ACTIVE)/g, "$1 · $2")
                .replace(/([\u4e00-\u9fff])\s+to\s*[：:]/g, "$1至：")
                .replace(/\bSpellbooks?\b/g, "法术书")
                .replace(/\bImprints?\b/g, "印记")
                .replace(/\bArm\b/g, "手臂")
                .replace(/\bgravend\b/gi, "墓终")
                .replace(/\bgravened\b/gi, "墓终")
                .replace(/\bAbility\s*[:：]/g, "能力：")
                .replace(/([\u4e00-\u9fff])[:：]\s*(?=\d)/g, "$1：")
                .replace(/^vs\s+(?=[\s\S]*[\u4e00-\u9fff])/i, "对比 ")
                .replace(/\bDividend:\s*/g, "分红：").replace(/\s*\/\s*sec\b/g, " / 秒")
                .replace(/\bMP\b/g, "魔力").replace(/\bAP\b/g, "行动点")
                .replace(/\bXP\b/g, "经验").replace(/\bHP\b/g, "生命")
                .replace(/([\u4e00-\u9fff])s(?=[\u4e00-\u9fff\s]|$)/g, "$1")
                .replace(/\uff08([^\uff08\uff09]*)\)/g, "\uff08$1\uff09");
      if (tk !== t) { stats.exact++; return tk; }
      return null;
    }
    if (isFormula(t)) { stats.template++; return words(t); }
    if (/^The /.test(t)) {
      var thz = EXACT[t.slice(4)] || LOWER[t.slice(4).toLowerCase()];
      if (thz) { stats.exact++; return thz; }
    }
    var hit = EXACT[t];
    if (hit !== undefined) { stats.exact++; return hit; }
    if (t.length <= 24 && /^[A-Z0-9 \/&.%-]+$/.test(t) && /[A-Z]/.test(t)) {
      var lc = t.toLowerCase();
      var uh = EXACT[lc] || LOWER[lc];
      if (uh !== undefined) { stats.exact++; return uh; }
    }
    var nn = NORM[t.replace(/\s+/g, " ").trim()];
    if (nn !== undefined) { stats.exact++; return nn; }
    var n2 = NORM2[norm(t)];
    if (n2 !== undefined) { stats.exact++; return n2; }
    var ci = LOWER[t.toLowerCase()];
    if (ci !== undefined) { stats.exact++; return ci; }
    if (t.indexOf("\n") >= 0) {
      var lines = t.split("\n"), out = [], okAll = true;
      for (var L = 0; L < lines.length; L++) {
        var one = lines[L], s1 = one.trim();
        if (!s1) { out.push(one); continue; }
        var x1 = EXACT[s1] || LOWER[s1.toLowerCase()];
        if (x1 === undefined) {
          var hitT = null;
          for (var k1 = 0; k1 < compiled.length; k1++) {
            var m1 = compiled[k1].re.exec(s1);
            if (m1) { hitT = fillWith(compiled[k1], m1); break; }
          }
          if (hitT === null) { okAll = false; break; }
          out.push(hitT);
        } else {
          out.push(x1);
        }
      }
      if (okAll) { stats.exact++; return out.join("\n"); }
    }
    for (var i = 0; i < compiled.length; i++) {
      var m = compiled[i].re.exec(t);
      if (m) { stats.template++; return fillWith(compiled[i], m); }
    }
    var tq2 = t.replace(/[’‘]/g, "'").replace(/[“”]/g, '"');
    if (tq2 !== t) {
      for (var i4 = 0; i4 < compiled.length; i4++) {
        var m4 = compiled[i4].re.exec(tq2);
        if (m4) { stats.template++; return fillWith(compiled[i4], m4); }
      }
    }
    var tcol = t.replace(/\s+/g, " ");
    if (tcol !== t) {
      for (var i3 = 0; i3 < compiled.length; i3++) {
        var m3 = compiled[i3].re.exec(tcol);
        if (m3) { stats.template++; return fillWith(compiled[i3], m3); }
      }
    }
    if (stats.misses.length < 200 && t.length > 12 && /[A-Za-z]{3,}/.test(t)) stats.misses.push(t.slice(0, 160));
    return null;
  }

  function fixPunct(node, t) {
    if (t === ")" || t === ".") {
      var prev = node.previousSibling, hops = 0, near = "";
      while (prev && hops < 4) {
        near += (prev.textContent || "");
        if (near.length > 60) break;
        prev = prev.previousSibling; hops++;
      }
      if (/[\u4e00-\u9fff]/.test(near)) return t === ")" ? "）" : "。";
    }
    return null;
  }

  var nodeCache = new WeakMap();
  var retryNodes = [];
  var retryTimer = null;

  function queueRetry(node) {
    if (retryNodes.indexOf(node) < 0 && retryNodes.length < 400) retryNodes.push(node);
    if (retryTimer) return;
    retryTimer = setTimeout(function () {
      retryTimer = null;
      var list = retryNodes;
      retryNodes = [];
      for (var i = 0; i < list.length; i++) {
        var n = list[i];
        if (n && n.isConnected && n.nodeValue) swapText(n);
      }
    }, 260);
  }

  function swapText(node) {
    var raw = node.nodeValue;
    if (!raw || !node.parentNode) return;
    // 含短码的中文节点：即使没有译文也去掉短码
    if (/:[a-z0-9_]{2,}:/i.test(raw) && /[一-鿿]/.test(raw)) {
      var sc2 = raw.replace(/[ 	]*:[a-z0-9_]{2,}:[ 	]*/gi, " ").replace(/[ 	]{2,}/g, " ").trim();
      if (sc2 !== raw.trim()) { node.nodeValue = sc2; stats.exact++; return; }
    }
    // 独立 emoji 短码节点（:xxx:）+ 相邻中文 → 清空
    if (/^:[a-z0-9_]{2,}:$/i.test(raw.trim())) {
      var nb2 = (node.nextSibling && node.nextSibling.nodeValue) || "";
      var pb2 = (node.previousSibling && node.previousSibling.nodeValue) || "";
      if (/[一-鿿]/.test(nb2 + pb2)) { node.nodeValue = ""; stats.exact++; return; }
    }
    // 独立的图标短码节点（如 milky_way）+ 相邻中文 → 清空
    if (/^:?[a-z0-9]+(?:_[a-z0-9]+)+:?$/i.test(raw.trim())) {
      var nb = (node.nextSibling && node.nextSibling.nodeValue) || "";
      var pb = (node.previousSibling && node.previousSibling.nodeValue) || "";
      if (/[\u4e00-\u9fff]/.test(nb + pb)) { node.nodeValue = ""; stats.exact++; return; }
    }
    // 图标短码残留："milky_way_日光辐照" → "日光辐照"（纯中文节点也要处理）
    if (/^(?:[a-z0-9]+_){1,4}(?=[\u4e00-\u9fff])/i.test(raw.trim())) {
      var cleaned = raw.replace(/^(?:[a-z0-9]+_){1,4}(?=[\u4e00-\u9fff])/i, "");
      if (cleaned !== raw) { node.nodeValue = cleaned; stats.exact++; return; }
    }
    // 英文复数后缀："战斗卷轴" + "s" 两个节点 → 后缀节点清空
    if (/^[sS]$/.test(raw.trim())) {
      var pv = (node.previousSibling && node.previousSibling.nodeValue) || "";
      if (/[\u4e00-\u9fff]/.test(pv)) { node.nodeValue = ""; stats.exact++; return; }
    }
    var pp = fixPunct(node, raw.trim());
    if (pp !== null) {
      node.nodeValue = pp;
      stats.exact++;
      return;
    }
    var cch = nodeCache.get(node);
    if (cch && cch.src === raw) {
      if (node.nodeValue !== cch.out) node.nodeValue = cch.out;
      stats.exact++; return;
    }
    if (lastSource.get(node) === raw) {
      var last = tries.get(node) || 0;
      var now = Date.now();
      if (now - last < 200) {
        stats.skipped++;
        queueRetry(node);
        return;
      }
      tries.set(node, now);
    } else {
      tries.set(node, Date.now());
    }
    var out = translate(raw);
    if (out === null) return;
    if (out === raw.trim()) return;
    lastSource.set(node, raw);
    out = out.replace(/([\u4e00-\u9fff]) +([\u4e00-\u9fff])/g, "$1$2");
    var lead = raw.match(/^\s*/)[0];
    var trail = raw.match(/\s*$/)[0];
    // BOUNDARY: 中文与相邻中文节点之间不要空格
    if (/[\u4e00-\u9fff：，。！？；）】」』]$/.test(out)) trail = "";
    if (/^[\u4e00-\u9fff（【「『]/.test(out)) lead = "";
    var fin = lead + polish(out) + trail;
    // 中文之间的多余空格、标点前空格一律去掉
    fin = fin.replace(/([\u4e00-\u9fff])[ \t]+([\u4e00-\u9fff])/g, "$1$2").replace(/[ \t]+([。，、！？：；）])/g, "$1");
    // 数字与中文单位之间保留一个空格（"0 战斗卷轴"）
    if (/^\s/.test(raw) && /^[\u4e00-\u9fff]/.test(out) && !/^\s/.test(fin)) fin = " " + fin;
    if (node.nodeValue === fin) return;
    node.nodeValue = fin;
    try { nodeCache.set(node, { src: raw, out: node.nodeValue }); } catch (e) {}
    stats.nodes++;
  }

  function swapAttrs(el) {
    var at = ["title", "aria-label", "placeholder"];
    for (var j = 0; j < at.length; j++) {
      var v = el.getAttribute(at[j]);
      if (!v) continue;
      var key = "@" + at[j];
      if (lastSource.get(el) === v + key) continue;
      var o = translate(v);
      if (o === null) continue;
      lastSource.set(el, v + key);
      el.setAttribute(at[j], o);
    }
  }

  var TIP_SEL = '[role="tooltip"], [data-radix-popper-content], [class*="z-[900009]"]';

  var elWritten = new WeakMap();
  var passStamp = new WeakMap();
  var cooledOnce = new WeakSet();
  function cooling(el, ms) {
    var now = Date.now();
    if (!cooledOnce.has(el)) {
      cooledOnce.add(el);
      passStamp.set(el, now);
      return false;                 // 首次出现立即处理，不做冷却
    }
    var last = passStamp.get(el) || 0;
    if (now - last < ms) return true;
    passStamp.set(el, now);
    return false;
  }

  function genericPass(el) {
    if (!el || el.nodeType !== 1 || !el.querySelectorAll) return;
    if (cooling(el, 600)) return;
    if (el.querySelector("button,a,input,select,textarea,[role=button]")) return;
    var t = (el.textContent || "").trim();
    var prev = elWritten.get(el);
    if (prev && t.length > prev.length && t.indexOf(prev) === 0) t = t.slice(prev.length).trim();
    if (!t || t.length < 8 || t.length > 600) return;
    if (CJK.test(t)) {
      var lat = (t.match(/[A-Za-z]/g) || []).length;
      var cjk = (t.match(/[\u4e00-\u9fff]/g) || []).length;
      if (lat < cjk * 2) return;            // 以中文为主的行不整体重写
    }
    if (el.querySelector && el.querySelector("p,h1,h2,h3,h4,li,table,ul,ol,section,div")) return;  // 含块级子元素则逐行处理
    if ((el.childElementCount || 0) > 10) return;  // 只处理单行级元素（低成本判据）
    // 含数字胶囊（tabular-nums）的行不做整体重写：数字块与单位会被挤在一起
    // 例外：战斗日志类句式（含数值的动态句）仍要整句重写，否则会出现半句英文
    var logHit = false;
    for (var lix = 0; lix < LOG_RULES.length; lix++) {
      if (LOG_RULES[lix][0].test((el.textContent || "").trim())) { logHit = true; break; }
    }
    if (!logHit && el.querySelector(".tabular-nums,[data-numeric]")) return;
    // 选项卡/切换按钮不做整体重写：切 tab 时 React 会局部更新，整行重写会残留旧文案
    if (el.closest('[role="tab"],[role="tablist"],[aria-selected],[data-tab]')) return;
    // 按钮内的多段（标签 + 徽章）逐个子元素处理；正文段落仍允许整句模板
    if (el.closest("button") && el.children && el.children.length >= 2) {
      var multi = 0;
      for (var ci = 0; ci < el.children.length; ci++) {
        if ((el.children[ci].textContent || "").trim()) multi++;
      }
      if (multi >= 2) {
        for (var cj = 0; cj < el.children.length; cj++) genericPass(el.children[cj]);
        return;
      }
    }
    var pre = (t.match(/^[\u2022\u00b7\-\u2013\u2014*\s]+/) || [""])[0];
    var core = t.slice(pre.length).trim();
    var out = translate(t);
    if (out === null) out = translate(t + ".");
    if (out === null && core) out = translate(core);
    if (out === null && core) out = translate(core + ".");
    if (out === null || out === t) return;
    var kids2 = el.children || [];
    for (var ki = 0; ki < kids2.length; ki++) {
      if ((kids2[ki].textContent || "").trim() === out.trim()) return;
    }
    out = polish(out);
    setTextStyled(el, out);
    try { elWritten.set(el, out); } catch (e) {}
    stats.template++;
    return;
    var bw = boldWordsOf(el);
    setRich(el, (pre && out.indexOf(pre) !== 0 ? pre : "") + out, bw);
    stats.template++;
  }

  function boldWordsOf(el) {
    var out = [], seen = {};
    var list = el.querySelectorAll ? el.querySelectorAll("strong,b,[class*='font-semibold'],[class*='text-ink-butter'],[class*='text-ink-rust'],[class*='text-olive'],[class*='text-teal']") : [];
    for (var i = 0; i < list.length && out.length < 6; i++) {
      var w = (list[i].textContent || "").trim();
      if (!w || w.length > 30 || seen[w]) continue;
      if (!/[A-Za-z\u4e00-\u9fff]/.test(w)) continue;
      seen[w] = 1;
      out.push({ text: w, tag: list[i].tagName.toLowerCase(), cls: typeof list[i].className === "string" ? list[i].className : "" });
    }
    return out;
  }


  function setTextInPlace(el, out) {
    if (NO_WRITE) return;
    try {
      var texts = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n;
      while ((n = w.nextNode())) texts.push(n);
      if (!texts.length) { return; }   // 不新建节点：避免 React removeChild 崩溃
      texts[0].nodeValue = out;
      for (var i = 1; i < texts.length; i++) texts[i].nodeValue = "";
    } catch (e) {}
  }

  function setTextStyled(el, out) {
    if (NO_WRITE) return;
    try {
      var kids = Array.prototype.slice.call(el.childNodes);
      var inl = [];
      for (var i = 0; i < kids.length; i++) {
        var n = kids[i];
        if (n.nodeType === 1 && /^(SPAN|STRONG|EM|B|CODE|U)$/.test(n.tagName)) inl.push(n);
      }
      if (!inl.length) { setTextInPlace(el, out); return; }
      var pre_ok = true;
      for (var g0 = 0; g0 < inl.length; g0++) {
        var tk0 = (inl[g0].textContent || "").trim();
        var z0 = EXACT[tk0] || LOWER[tk0.toLowerCase()] || tk0;
        if (tk0 && out.indexOf(z0) < 0 && out.indexOf(tk0) < 0) { pre_ok = false; break; }
      }
      if (!pre_ok) { setTextInPlace(el, out); return; }
      for (var j = 0; j < kids.length; j++) {
        var c = kids[j];
        if (c.nodeType === 1 && inl.indexOf(c) >= 0) {
          var term = (c.textContent || "").trim();
          var zterm = EXACT[term] || LOWER[term.toLowerCase()] || translate(term) || term;
          var at = out.indexOf(zterm, cursor);
          var useLen = zterm.length;
          if (at < 0) {
            at = out.indexOf(term, cursor);
            useLen = at >= 0 ? term.length : -1;
          }
          if (at < 0) {
            var pre = zterm.slice(0, 2);
            at = pre ? out.indexOf(pre, cursor) : -1;
            useLen = at >= 0 ? pre.length : -1;
          }
          if (at < 0) { ok = false; break; }
          if (/[A-Za-z]/.test(term) && !/[A-Za-z]/.test(zterm) && zterm !== term) {
            try {
              var tn0 = c.firstChild;
              if (tn0 && tn0.nodeType === 3) tn0.nodeValue = out.substr(at, useLen);
            } catch (e) {}
          }
          plan.push({ node: c, el: true, at: at, len: useLen });
          cursor = at + useLen;
        } else if (c.nodeType === 3) {
          plan.push({ node: c, el: false });
        }
      }
      if (!ok) { setTextInPlace(el, out); return; }
      var prev = 0;
      for (var q = 0; q < plan.length; q++) {
        var it = plan[q];
        if (it.el) { prev = it.at + it.len; continue; }
        var nextAt = out.length;
        for (var k = q + 1; k < plan.length; k++) if (plan[k].el) { nextAt = plan[k].at; break; }
        it.node.nodeValue = out.slice(prev, nextAt);
        prev = nextAt;
      }
    } catch (e) { setTextInPlace(el, out); }
  }

  function polish(s) {
    // 中文文本里的 emoji 短码（:milky_way: 等）直接去掉
    if (/[一-鿿]/.test(s) && /:[a-z0-9_]{2,}:/.test(s)) {
      s = s.replace(/[ 	]*:[a-z0-9_]{2,}:[ 	]*/gi, " ").replace(/[ 	]{2,}/g, " ").trim();
    }
    // 图标短码残留："milky_way_日光辐照" → "日光辐照"
    s = s.replace(/^(?:[a-z0-9]+_){1,4}(?=[\u4e00-\u9fff])/i, "");
    return s.replace(/。。+/g, "。")
            .replace(/，。/g, "。")
            .replace(/([\u4e00-\u9fff])[:：](?=[0-9A-Za-z])/g, "$1：")
            .replace(/：\s+(?=[0-9A-Za-z])/g, "：")
            .replace(/(\d)\s*([分秒])/g, "$1 $2")
            .replace(/([\u4e00-\u9fff])(es|s)\b/g, "$1")
            .replace(/(\d)([\u4e00-\u9fff])/g, "$1 $2")
            .replace(/([\u4e00-\u9fff])\s+([\u4e00-\u9fff])/g, "$1$2");
  }

  function esc(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function setRich(el, out, words) {
    setTextInPlace(el, out); return;
    if (!words || !words.length) { el.textContent = out; return; }
    out = polish(out);
    var html = esc(out);
    for (var i = 0; i < words.length; i++) {
      var it = words[i];
      var w = esc(it.text);
      var tag = /^(strong|b|em|i|span|u|code)$/.test(it.tag || "") ? it.tag : "span";
      var cls = (it.cls || "").replace(/"/g, "");
      var open = "<" + tag + (cls ? ' class="' + cls + '"' : "") + ">";
      if (html.indexOf(open + w + "</" + tag + ">") >= 0) continue;
      var at = html.indexOf(w);
      if (at < 0) continue;
      html = html.slice(0, at) + open + w + "</" + tag + ">" + html.slice(at + w.length);
    }
    el.innerHTML = html;
  }

  function dedupe(t) {
    if (t.length < 24 || t.length % 2 !== 0) return null;
    var half = t.length / 2;
    var a = t.slice(0, half).trim(), b = t.slice(half).trim();
    return a === b ? a : null;
  }

  function tipPass(el) {
    if (!el || !el.matches || !el.matches(TIP_SEL)) return;
    if (el.children && el.children.length > 1) return;   // 多行结构不整体压平
    var t = (el.textContent || "").trim();
    if (!t || t.length < 12) return;
    var dup = dedupe(t);
    if (dup) t = dup;
    var body = CJK.test(t) ? t.replace(/^[\u4e00-\u9fff\s：:]+/, "") : t;
    if (!body || CJK.test(body) || body.length < 12) return;
    var out = translate(body);
    if (out === null) out = translate(body + ".");
    if (out === null) return;
    var bw = boldWordsOf(el);
    var title = el.querySelector(".font-semibold");
    if (title && CJK.test((title.textContent || ""))) {
      setTextInPlace(el, out);
    } else {
      setRich(el, out, bw);
    }
    stats.template++;
  }

  function inTip(el) {
    return !!(el && el.closest && el.closest(TIP_SEL));
  }

  function mixedPass(el) {
    if (!el || el.nodeType !== 1 || !el.querySelectorAll) return;
    if (!inTip(el)) return;
    if (el.querySelectorAll("*").length > 10) return;
    var t = el.textContent || "";
    if (!/[\u4e00-\u9fff]/.test(t)) return;
    var idx = t.search(/[\u4e00-\u9fff]/);
    if (idx < 8) return;
    var head = t.slice(0, idx);
    if ((head.match(/[A-Za-z]/g) || []).length < 12) return;
    var out = translate(head.trim());
    if (out === null) out = translate(head.trim() + ".");
    if (out === null) return;
    setTextInPlace(el, out + t.slice(idx));
    stats.template++;
  }

  var budget = 400;
  var queue = [];
  var queued = false;

  function push(el) {
    if (!el || el.nodeType !== 1) return;
    if (walked.has(el)) return;
    walked.add(el);
    queue.push(el);
  }

  function flush() {
    queued = false;
    var work = queue;
    queue = [];
    var used = 0;
    for (var i = 0; i < work.length; i++) {
      var root = work[i];
      if (root.nodeType === 11) { if (!root.host || !root.host.isConnected) continue; }
      else if (!root.isConnected) continue;
      try {
      tipPass(root);
      var tips = root.querySelectorAll ? root.querySelectorAll(TIP_SEL) : [];
      for (var tg = 0; tg < tips.length; tg++) tipPass(tips[tg]);
      genericPass(root);
      var gkids = root.querySelectorAll ? root.querySelectorAll("*") : [];
      for (var gk = 0; gk < gkids.length && gk < 24; gk++) { genericPass(gkids[gk]); mixedPass(gkids[gk]); }
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
      var n;
      while ((n = w.nextNode())) {
        swapText(n);
        if (++used > budget) break;
      }
      swapAttrs(root);
      var els = root.querySelectorAll ? root.querySelectorAll("[title],[aria-label],[placeholder]") : [];
      for (var k = 0; k < els.length && used < budget; k++) { swapAttrs(els[k]); used++; }
      } catch (err) { /* 任何异常都不能影响游戏本身 */ }
      if (used > budget) {
        for (var r = i + 1; r < work.length; r++) queue.push(work[r]);
        break;
      }
    }
    if (queue.length) schedule();
  }

  function schedule() {
    if (queued) return;
    queued = true;
    if (window.requestAnimationFrame) requestAnimationFrame(flush);
    else setTimeout(flush, 16);
  }

  var sweepTimer = null;
  var sweepAt = 0;
  var sweepDirty = true;
  var lastSweep = 0;
  // Service Worker 保持原样：删掉 navigator.serviceWorker 会让游戏里未做空判的调用抛错，
  // 进而触发它自己的错误边界重载页面（实测进存档必刷）。
  // —— 刷新诊断：记录上次会话最后动作，重载后读回 ——
  try {
    var DIAG = false;
    try { DIAG = localStorage.getItem("zh.diag") === "1"; } catch (x) {}
    var prevD = sessionStorage.getItem("zh.diag.last");
    if (DIAG && prevD) console.log("[zh-diag] 上次页面动作:", prevD);
    var navT = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0] || {}).type || "?";
    if (DIAG) console.log("[zh-diag] 本次加载类型:", navT);
    sessionStorage.setItem("zh.diag.last", "boot");
    document.addEventListener("keydown", function (e) {
      try { sessionStorage.setItem("zh.diag.last", "key:" + (e.key || e.code) + " @" + Math.round(performance.now())); } catch (x) {}
    }, true);
    document.addEventListener("click", function (e) {
      try {
        var t = e.target && e.target.closest ? (e.target.closest("button,a,[role=button],input") || e.target) : e.target;
        var tx = t && (t.textContent || t.value || t.tagName || "").trim().slice(0, 40);
        sessionStorage.setItem("zh.diag.last", "click:" + tx + " @" + Math.round(performance.now()));
      } catch (x) {}
    }, true);
    window.addEventListener("pagehide", function () {
      try {
        var log = JSON.parse(localStorage.getItem("zh.diag.log") || "[]");
        log.push({ at: new Date().toISOString().slice(11, 19), last: sessionStorage.getItem("zh.diag.last") || "?", nav: navT });
        while (log.length > 20) log.shift();
        localStorage.setItem("zh.diag.log", JSON.stringify(log));
      } catch (x) {}
    });
    try {
      var hist = JSON.parse(localStorage.getItem("zh.diag.log") || "[]");
      if (DIAG && hist.length) {
        console.log("[zh-diag] 历史卸载记录(共" + hist.length + "条):");
        hist.slice(-6).forEach(function (r) { console.log("   " + r.at + "  last=" + r.last + "  nav=" + r.nav); });
      }
    } catch (x) {}
  } catch (e) {}
  var sweepSkip = 0;
  var sweepBackoff = 0;
  function allTextNodes() {
    var list = [];
    for (var r = 0; r < ROOTS.length; r++) {
      try {
        var w = document.createTreeWalker(ROOTS[r], NodeFilter.SHOW_TEXT, null), n;
        while ((n = w.nextNode())) list.push(n);
      } catch (e) {}
    }
    return list;
  }

  function sweep() {
    if (sweepSkip) { sweepSkip--; return; }
    if (!sweepDirty && Date.now() - lastSweep < 3000) { return; }   // 无变动时不重复全表扫描
    sweepDirty = false;
    lastSweep = Date.now();
    var list = [], all = allTextNodes();
    for (var j = 0; j < all.length; j++) {
      var v = all[j].nodeValue;
      if (v && /[A-Za-z]{3,}/.test(v)) list.push(all[j]);
    }
    if (!list.length) return;
    var batch = 300;
    for (var i = 0; i < batch && i < list.length; i++) {
      swapText(list[(sweepAt + i) % list.length]);
    }
    sweepAt = (sweepAt + batch) % list.length;
    try {
      var boxes = [];
      for (var ri2 = 0; ri2 < ROOTS.length; ri2++) {
        var q3 = ROOTS[ri2].querySelectorAll ? ROOTS[ri2].querySelectorAll("p,div,span,li") : [];
        for (var qi3 = 0; qi3 < q3.length && boxes.length < 150; qi3++) {
          var el3 = q3[qi3];
          if (el3.children.length > 6) continue;
          var tx = (el3.textContent || "").trim();
          if (tx.length < 12 || tx.length > 220) continue;
          if (!/[A-Za-z]{3,}/.test(tx)) continue;
          boxes.push(el3);
        }
      }
      for (var bi = 0; bi < boxes.length; bi++) genericPass(boxes[bi]);
    } catch (e) {}
    try {
      var attrs = [];
      for (var ri = 0; ri < ROOTS.length; ri++) {
        var q = ROOTS[ri].querySelectorAll ? ROOTS[ri].querySelectorAll("[placeholder],[title],[aria-label]") : [];
        for (var qi = 0; qi < q.length && attrs.length < 200; qi++) attrs.push(q[qi]);
      }
      for (var ai = 0; ai < attrs.length; ai++) swapAttrs(attrs[ai]);
    } catch (e) {}
  }

  function boot() {
    if (!document.body) {
      document.addEventListener("DOMContentLoaded", boot, { once: true });
      return;
    }
    try { bootInner(); } catch (e) { try { console.error("[zh-patch] BOOT ERROR", e && e.message); } catch (e2) {} }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { try { boot(); } catch (e) {} }, { once: true });
  else setTimeout(function () { try { boot(); } catch (e) {} }, 0);
  function bootInner() {
    push(document.body);
    schedule();
    if (!sweepTimer) {
      // 空闲时扫描：避免与存档/战斗等长任务抢主线程
      var tick = function () {
        var t0 = (window.performance && performance.now) ? performance.now() : Date.now();
        try { sweep(); } catch (e) {}
        var dt = ((window.performance && performance.now) ? performance.now() : Date.now()) - t0;
        window.__zhSweepMs = dt;
        if (dt > 60) sweepBackoff = Math.min(6, sweepBackoff + 1);
        else if (dt < 20 && sweepBackoff > 0) sweepBackoff--;
        if (sweepBackoff) sweepSkip = sweepBackoff;
        setTimeout(tick, 600 + sweepBackoff * 400);
      };
      sweepTimer = 1;
      if (window.requestIdleCallback) requestIdleCallback(function () { tick(); }, { timeout: 1500 });
      else setTimeout(tick, 600);
    }
    moHandler = function (muts) {
      var touched = false;
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        if (m.type === "characterData") {
          swapText(m.target);
          continue;
        }
        for (var k = 0; k < m.addedNodes.length; k++) {
          var nd = m.addedNodes[k];
          if (nd.nodeType === 3) {
            swapText(nd);
            var tpn = nd.parentElement;
            if (tpn) { genericPass(tpn); mixedPass(tpn); genericPass(tpn.parentElement); }
            touched = true;
          }
          else if (nd.nodeType === 1) {
            // 同步处理：提示框这类小节点立即翻译，避免先闪一帧英文
            var quick = nd.querySelectorAll ? nd.querySelectorAll(TIP_SEL) : [];
            if (nd.matches && nd.matches(TIP_SEL)) { tipPass(nd); mixedPass(nd); genericPass(nd); }
            for (var q = 0; q < quick.length; q++) { tipPass(quick[q]); mixedPass(quick[q]); genericPass(quick[q]); }
            var small = nd.querySelectorAll ? nd.querySelectorAll("*") : [];
            if (nd.children && nd.children.length + small.length <= 12) {
              for (var s = 0; s < small.length; s++) { mixedPass(small[s]); }
            }
            push(nd); touched = true;
          }
        }
      }
      sweepDirty = true;
      if (queue.length) {
        if (queue.length <= 12) { queued = false; try { flush(); } catch (e) { schedule(); } }
        else schedule();
      }
    };
    registerRoot(document);
    scanShadows(document);
    setInterval(function () {
      var list = [];
      for (var ri = 0; ri < ROOTS.length; ri++) {
        try { var q2 = ROOTS[ri].querySelectorAll(TIP_SEL); for (var qi2 = 0; qi2 < q2.length; qi2++) list.push(q2[qi2]); } catch (e) {}
      }
      for (var i = 0; i < list.length && i < 40; i++) {
        tipPass(list[i]);
        genericPass(list[i]);
        var kids = list[i].querySelectorAll("*");
        for (var k = 0; k < kids.length && k < 24; k++) { genericPass(kids[k]); mixedPass(kids[k]); }
      }
    }, 120);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
