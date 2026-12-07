# 墓终（Gravend）简体中文汉化

非官方简体中文汉化层，用于网页游戏 **Gravend**（作者 FOOTOFTHEHARE）。
本项目只包含汉化补丁与构建脚本，游戏本体资源版权归原作者所有。

## 在线试玩（托管版）

https://linlei0102.github.io/gravend-zh/

## 汉化方式

三层叠加，互不干扰：

| 层 | 做法 | 覆盖范围 |
|---|---|---|
| ① 语言包 | 把作者自带的 `zh-Hans` 覆盖文件补全 | 界面文案、职业记忆、预兆 |
| ② 主包注入 | 用原始 `index-dyHaWIeK.js` + 补全后的语言包重建 | 语言包能覆盖的一切 |
| ③ DOM 补丁 | `zh-dialogue-patch.js` 运行时替换（含影子根、属性、拼句） | 数据层名称/描述、运行时拼接句、战斗日志 |

词表规模：**18,148 条**（精确串 + 句式模板 + 日志正则）。

## 目录

```
docs/                 ← 可直接部署的站点（GitHub Pages 用这个目录）
tools/                ← 构建与分析脚本
data/dom_dict2.json   ← 主词表
data/audit/           ← 任务/物品/描述的抽取与译文分片
extracted/data/locales/zh-Hans/   ← 补全后的语言包源文件
site-original/        ← 原站镜像（未入库，重建时需要）
dist/                 ← 本地开发用站点（未入库）
```

## 重建流程

```bash
python tools/patch.py            # 语言包注入主包（输出 dist/assets/index-dyHaWIeK.js）
python tools/regen_dompatch.py   # 生成 DOM 补丁
python tools/stamp2.py           # 补丁打版本号
python tools/finalize.py         # 主包固定原名 + 首页标签 + 中文标题
python tools/build_docs.py       # 生成 docs/（相对路径 + 404 回退）
```

> 主包文件名必须保持 `index-dyHaWIeK.js`。游戏会校验自身资源名，改名会被判定为「资源已更新」并重载页面。

## 运行时开关

| 键 | 作用 |
|---|---|
| `gravend.zh.disabled=1` | 完全停用汉化，看英文原文 |
| `gravend.zh.mode="dom"` | 改走 DOM 模式（游戏英文 + 运行时翻译） |
| `gravend.zh.domoff=1` | 只写语言键，不启动 DOM 层 |
| `gravend.zh=1` | 输出 `[zh-diag]` 诊断日志 |

## 已知取舍

- **加粗会丢**：含高亮词的句子按整句重写，中文语序优先；保留 span 会让语序错乱。
- **按钮内多段拆分**：按钮里的「标签 + 徽章」逐段翻译，避免布局被打散。
- **引擎报错**：Pixi 的 `isInteractive is not a function` 是游戏自身问题，不做拦截（拦截会拖慢主线程）。

## 声明

本项目为学习与个人使用目的的汉化补丁，不含游戏美术、音频等资源。
游戏本体版权归 FOOTOFTHEHARE 所有，请支持原作者。
