// ══════════════════════════════════════════════════════════════════
//  NovaForge — 通用知识笔记 Typst 模板（完整可编译）
//  适用于：考研/考公/专业课/科研/项目/竞赛
//  编译方式：typst compile template.typ
//  同目录需有 preamble.typ 和 fuxi-pdf-qr.svg（三个文件一起复制；不要二维码时把下面的 skill-qr 改成 false）
// ══════════════════════════════════════════════════════════════════

#import "preamble.typ": *

// ── fuxi-pdf 姓名：做给谁就印谁（封面一行 + 每页页脚左侧），默认 none 什么都不印 ──
// 来源顺序：用户明说的名字（“做给朋友 …”“put NAME on it”）> 用户交来的本人考卷 / 样卷上印的姓名与 user id > none。
// 不从账号邮箱、git 配置、文件路径或以前的会话里猜；真实姓名不写进公开仓库和示例。
#let candidate-name = none   // 例："Alex Chen"
#let candidate-id = none     // 例："a2chen"
#let candidate-prefix = "姓名："  // 封面名字前的标签按成品语言；英文成品写 "Prepared for: "
#let candidate-label = {
  let parts = ()
  if candidate-name != none { parts.push(candidate-name) }
  if candidate-id != none { parts.push("(" + candidate-id + ")") }
  if parts.len() > 0 { parts.join(" ") } else { none }
}
#set page(footer: context {
  set text(size: 8pt, fill: gray)
  grid(columns: (1fr, auto, 1fr), align(left)[#candidate-label], counter(page).display(), [])
})

// ══════════════════════════════════════════════════════════════════
//  封面
// ══════════════════════════════════════════════════════════════════

#cover(
  "<科目/项目名称>",
  subtitle: "<副标题/考试全称>",
  description: "<一句话定位>",
  refs: ("参考：<教材/资料1>  |  <教材/资料2>",),
  author: "一叶知秋",
  field: "<机构/方向>",
  module: "<模块名>",
  version: "1.0",
  date: "<日期>",
)

#if candidate-label != none {
  align(center, text(size: 0.95em, fill: title-color)[#candidate-prefix#candidate-label])
  v(0.6em)
}

// ── fuxi-pdf 二维码：只在封面放一次，约 2 cm，指向本 skill 的仓库 ──
// 用户说不要二维码（“不要二维码”“remove the QR code”）就把 skill-qr 改成 false，整块连同留白一起去掉。
// 英文成品把标签换成 "Made with fuxi-pdf · scan to get the skill"；双语可两句都写，中间用 \ 换行。
// fuxi-pdf-qr.svg 和本文件、preamble.typ 放在同一目录；重新生成 SVG：python tools/make_qr.py
#let skill-qr = true
#let skill-qr-label = [用 fuxi-pdf 制作 · 扫码获取这个 skill]
#if skill-qr {
  align(center, grid(
    columns: 2,
    column-gutter: 3mm,
    align: horizon + left,
    image("fuxi-pdf-qr.svg", width: 2cm),
    text(size: 8pt, fill: rgb("#5A6B70"))[
      #skill-qr-label \
      #link("https://github.com/stevensun1005/fuxi-pdf")[#raw("github.com/stevensun1005/fuxi-pdf")]
    ],
  ))
  v(1em)
}

// ══════════════════════════════════════════════════════════════════
//  范围说明（如有多个方向/模块）
// ══════════════════════════════════════════════════════════════════

#scope-table((
  ["<模块A>", "<内容>"],
  [*<模块B>*, *<内容> ← 本资料对应*],
))

// ══════════════════════════════════════════════════════════════════
//  使用说明
// ══════════════════════════════════════════════════════════════════

#usage-guide()

// ══════════════════════════════════════════════════════════════════
//  目录
// ══════════════════════════════════════════════════════════════════

#outline()

// ══════════════════════════════════════════════════════════════════
//  第一模块
// ══════════════════════════════════════════════════════════════════

= 第一模块 <模块名>

== 第1章 <章名>

#knowtitle[1.1 概念引入]

<本节要解决什么问题？为什么重要？>

#knowtitle[1.2 核心原理/公式]

#formula[$<核心内容>$]

#infobox[<提示>]

#warning[<常见误区>]

#knowtitle[1.3 方法技巧]

#text(fill: emph-color, weight: "bold")[要点：]
- <技巧1>
- <技巧2>

#knowtitle[1.4 典型示例]

#examenv(
  title: "<标题>",
  body: [<示例展示>],
)

#knowtitle[1.5 真题/实战]

#examenv(
  title: "<来源+年份+描述>",
  body: [<题目和解答>],
)

#knowtitle[1.6 巩固练习]

#pracenv(
  title: "<标题>",
  body: [<练习>],
)

#knowtitle[1.7 课后作业]

#hwenv(
  title: "<标题>",
  body: [<题目>],
)

#sep()

// ══════════════════════════════════════════════════════════════════
//  更多章节...（复制上面的结构）
// ══════════════════════════════════════════════════════════════════

// ══════════════════════════════════════════════════════════════════
//  专题/题型专项总结
// ══════════════════════════════════════════════════════════════════

= 专题/题型专项总结

#text(fill: gray, size: 0.85em)[版本 1.0 · 最后修订 <日期>]

#v(0.3em)

#knowtitle[专题一：<名称>]

#text(weight: "bold")[方法总结：]<说明>

#formula[$<核心公式/原理>$]

#text(fill: super-color, size: 0.85em, weight: "bold")[关联：]
#text(fill: super-color, size: 0.85em)[<来源>]

#text(weight: "bold")[典型示例：]

#examenv(
  title: "<标题>",
  body: [<展示>],
)

#text(weight: "bold")[配套练习：]

#pracenv(
  title: "<标题>",
  body: [<练习>],
)

#v(0.5em)

// ── 更多专题... ──

#sep()

// ── 速查表 ──

== 核心速查表

*模块一：<名称>*

#table(
  columns: (auto, auto),
  fill: (light-gray, white),
  stroke: 0.5pt,
  [条目], [内容],
  [<条目A>], [$<内容>$],
  [<条目B>], [$<内容>$],
)

#v(0.5em)

// ── 作业答案 ──

== 作业答案与提示

*第1章 <章名>*

+ <答案> （说明）
+ <答案> （说明）

// ── 拓展阅读/参考文献 ──

== 拓展阅读与参考文献

+ *[1]* <作者>.<标题>. <出版社>，<年份>. \
  #text(fill: gray, size: 0.85em)[<备注>]

#v(0.5em)

#text(fill: gray, size: 0.85em)[<致谢> | 一叶知秋 | 最后修订 <日期>]

// ══════════════════════════════════════════════════════════════════
//  结尾
// ══════════════════════════════════════════════════════════════════

#v(2em)

#align(center, text(size: 1.5em, weight: "bold", fill: title-color)[—— 保持学习！——])
