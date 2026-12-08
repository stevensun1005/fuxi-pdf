<p align="center">
  <img src="docs/assets/banner.svg" alt="复习pdf：逐页精讲、紧凑公式纸与详细考场资料" width="100%">
</p>

<h1 align="center">fuxi-pdf · 复习pdf</h1>

<p align="center"><strong>把课件讲清楚，把重点整理成能打印的参考资料。</strong></p>

<p align="center">
  <a href="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml"><img src="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml/badge.svg" alt="Validate skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/skill_%26_code-MIT-26705d" alt="Skill and code: MIT"></a>
  <a href="references/sources.md"><img src="https://img.shields.io/badge/course_demos-CC_BY--NC--SA_4.0-26705d" alt="Course demos: CC BY-NC-SA 4.0"></a>
  <img src="https://img.shields.io/badge/for-Codex_%C2%B7_Claude_Code-173e36" alt="For Codex and Claude Code">
</p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="#示例">示例</a> ·
  <a href="#安装">安装</a> ·
  <a href="#使用">使用</a> ·
  <a href="#许可与署名">许可</a>
</p>

**fuxi-pdf 是一个 AI 编程助手的 skill**（Codex、Claude Code 均可用）。把 PDF/PPTX 课件、教材或考试说明交给它，得到带原页码的复习 PDF，并附可编辑的 `.tex` / `.typ` 源稿和来源台账，方便继续修改。它不是独立软件：读懂材料、写讲解由助手完成，仓库提供做法、模板和检查脚本。

## 三种成品

| 成品 | 适合 | 样子 | 示例 |
| --- | --- | --- | --- |
| **逐页精讲** | 想弄懂每页课件讲了什么 | 原页在上，下面像老师讲课一样逐个知识点讲；图、公式、例子都讲到，公式写成板书。默认是适合屏幕阅读的长页，要打印可指定 A4 / Letter | [15 页 PDF](examples/output/slide-walkthrough.pdf) |
| **公式纸** | 考场只准带一两页 | 一页或正反两面，多栏三色密排；可只写公式，按主题或按题型排，出普通版和高亮版 | [单页](examples/compact-math/cheatsheet.pdf) · [考场公式纸](examples/formula-sheet/formula-sheet.pdf) |
| **详细参考册** | 系统复习、开卷查阅 | 按考点组织，保留推理、对比、例子和答题句；可带目录和索引 | [18 页 PDF](examples/output/exam-reference.pdf) |

只要一种就只做一种，也可以一起做。还能做完整复习包（三册 + 课程图）、章节笔记（概念、公式、方法、例题、练习、复盘）、练习卷，以及模拟卷：无答案的题目卷加独立详解，题量、时长、总分可以指定；手上有老师发的样卷或往年卷，也可以只让它写逐题详解。有公式纸时，详解每一步先抄公式纸上的原公式并标出位置，再代数字。

不带进考场的成品（精讲、复习包、笔记、练习卷、模拟卷与详解）封面会印一个指向本仓库的小二维码；公式纸和详细参考册不印。不想要可以让它去掉，见[常见问题](#常见问题)。

## 示例

下面全部取自 MIT OpenCourseWare 公开课程，是独立编写的学习资料，不是官方答案。

### 逐页精讲 + 详细参考册 · MIT 6.033 第 14 讲（容错与 RAID）

15 页课件 → 15 页中文逐页精讲（116 个知识点全部讲到）+ 18 页中英双语参考册（7 个考点、14 道自编短答、5 个附录、目录与索引）。

| 逐页精讲 · 原页 12：RAID 4 | 参考册 · 第 4 页：可用性换算 |
| --- | --- |
| ![逐页精讲预览](docs/assets/walkthrough.png) | ![双语参考册预览](docs/assets/exam-reference.png) |

[课件](examples/input/demo-slides.pdf) · [逐页精讲](examples/output/slide-walkthrough.pdf) · [参考册](examples/output/exam-reference.pdf) · [示例说明](examples/README.md)

### 公式纸 · MIT 18.06SC 线性代数

**单页 cheatsheet**：21 份讲义摘要压进 1 个 Letter 横向页面，20 个主题，英文为主、4 处难点补中文。
[PDF](examples/compact-math/cheatsheet.pdf) · [源稿与取舍](examples/compact-math/README.md)

![英文为主的单页线性代数 cheatsheet](examples/compact-math/preview-english.png)

**只准带公式的考场公式纸**：同一批内容排成按主题版（15 个主题）和题型版（13 个题型块，块里按解题顺序放齐公式），各有普通版和高亮版；配一套 6 题、32 分的模拟卷：题目卷不带答案，详解每步原公式与公式纸逐字相同，并标出在两张纸上的位置。
[按主题版](examples/formula-sheet/formula-sheet.pdf) · [题型版](examples/formula-sheet/formula-sheet-bytype.pdf) · [题目卷](examples/formula-sheet/mock-exam.pdf) · [详解](examples/formula-sheet/solutions.pdf) · [高亮版与源稿](examples/formula-sheet/README.md)

![按主题版（左）与题型版（右）公式纸的高亮版](examples/formula-sheet/preview-sheets.png)

## 安装

需要：

- Codex 或 Claude Code（支持本地 skills），以及 Git；
- 生成 PDF 用的排版工具：XeLaTeX（TeX Live / MiKTeX，推荐）或 Typst；
- 一款中文字体：默认模板用宋体（SimSun），没有时可换成已安装的 Noto Sans CJK SC（思源黑体）、微软雅黑等。

没有 XeLaTeX 或 Typst 时，也可以只要 Markdown 版。

把仓库克隆到 skills 目录，目录名保持 `fuxi-pdf`：

```sh
# Codex（macOS / Linux）
git clone https://github.com/stevensun1005/fuxi-pdf.git "${CODEX_HOME:-$HOME/.codex}/skills/fuxi-pdf"

# Claude Code（macOS / Linux）
git clone https://github.com/stevensun1005/fuxi-pdf.git ~/.claude/skills/fuxi-pdf
```

```powershell
# Codex（Windows PowerShell）
$skills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $env:USERPROFILE '.codex\skills' }
git clone https://github.com/stevensun1005/fuxi-pdf.git (Join-Path $skills 'fuxi-pdf')

# Claude Code（Windows PowerShell）
git clone https://github.com/stevensun1005/fuxi-pdf.git (Join-Path $env:USERPROFILE '.claude\skills\fuxi-pdf')
```

装好后新开一个会话。更新已有安装用 `git pull`；改过里面的文件，先备份再更新。

## 使用

附上课件或教材；有 syllabus、考试范围、纸张规定、往年题，一起给，重点会更准。然后直接说要什么：

```text
使用 $fuxi-pdf，帮我把这些课件做成逐页精讲和一页公式纸。
```

（Claude Code 里也可以用 `/fuxi-pdf`，或直接描述需求。）

没说清的选项，它会在开始前一次问齐，已经说了的不再问：

| 选项 | 可选 |
| --- | --- |
| 公式纸页数 | 一页 / 两页（正反面）/ 不限页（即详细参考册） |
| 语言 | 英文为主 / 中文解释较多 / 完整中英双语；每份成品可以不同 |
| 公式纸排法（一页 / 两页时） | 按主题 / 按题型 / 两种都做 |
| 模拟卷 | 题量 / 时长 / 总分 / 题型与范围 / 能否带公式纸 / 题目卷 + 详解，或只要详解 |

默认交付到当前目录的 `outputs/复习pdf-<课程名>/`（中间文件在 `work/`，也可以指定位置）：PDF、对应的 `.tex` 或 `.typ` 源稿、`coverage.csv`（每张源页去了哪里）和 `coverage-report.md`（压缩、省略和核对情况）。

<details>
<summary><strong>更多可直接复制的请求</strong></summary>

```text
使用 $fuxi-pdf，把这些线性代数材料整理成一页 Letter 横向公式纸。
英文为主，只在易混处补中文；多栏、窄边距、黑蓝红三色，不要页脚。
```

```text
使用 $fuxi-pdf，考试只准带一张正反面、只能写公式的公式纸。
按题型排，做普通版和高亮版；再出一份模拟卷详解，每步标出公式在纸上的位置。
```

```text
使用 $fuxi-pdf，按第 1–8 讲出一套模拟卷：6 道计算题、90 分钟、总分 50，考场可带一张公式纸。
题目卷不带答案，详解另出一份，每步标出用的是公式纸上哪条公式。
```

```text
使用 $fuxi-pdf，这是老师发的样卷（sample test），帮我写逐题详解。
题号和分值按原卷；每步对照我的公式纸，标出公式在纸上的位置；英文答题句。
```

```text
使用 $fuxi-pdf，我需要从零学这门课。
学习册：原课件在上、中文精讲在下，每页都讲，加具体例子。
参考册：不限页数，完整中英双语，先中文讲机制，再给英文答题句。
```

```text
使用 $fuxi-pdf，逐页解释这份课件，只要学习册。
中文讲清每个图、公式、代码和例子，保留英文术语。
```

</details>

## 质量怎么保证

- **每页有去向**：每张源页登记为已覆盖、重复、行政页或空白页（后三种写明理由），还有未决的页就不算完成；限页版写明省略了什么。
- **逐点不漏讲**：逐页精讲先把每页的标题、bullet、图、公式、例子列成知识点，脚本检查每个点都有讲解，再回原页逐个复核。
- **公式带条件**：保留符号、单位和适用前提；推导和计算写成一步一行的板书。
- **成品真的看过**：编译后渲染每一页，检查缺字、公式、表格、重叠和打印尺寸。
- **重点有依据**：区分老师明说的、从题目看出的和整理者推断的；自编题不冒充真题。

各示例的核对过程见 [验证记录](docs/validation.md)。

## 常见问题

<details>
<summary><strong>一页装不下怎么办？</strong></summary>

按全部主题分配空间，留下有依据的重点、公式条件和关键方法，并写明省略了什么。不会悄悄加页、截断公式或无限缩小字号。想要完整讲解，可以另做逐页精讲或参考册。

</details>

<details>
<summary><strong>扫描件、公式很多的课件能处理吗？</strong></summary>

取决于助手能用的 OCR 和渲染工具。公式、图和版面关系会看原页图像核对；认不准的内容标为未决，不凭空补全。

</details>

<details>
<summary><strong>做好的资料能带进考场吗？</strong></summary>

以你的考试规定为准：能不能带、几页、单面还是双面，都按你提供的规定来。“不限页”只是篇幅选择，不代表考试允许。

</details>

<details>
<summary><strong>成品封面上的二维码是什么？能去掉吗？</strong></summary>

扫码打开本仓库，旁边印着“用 fuxi-pdf 制作”和网址，方便看到资料的人拿到这个 skill。只印在封面或第一页，约 2 cm；公式纸、单页 cheatsheet、详细参考册不印，你说要带进考场的资料也不印。不想要就说“不要二维码”，它会去掉（LaTeX 源稿里是 `\skillqrfalse`）。

</details>

## 参与开发

问题和建议请提 [Issue](https://github.com/stevensun1005/fuxi-pdf/issues)，也欢迎 [Pull Request](https://github.com/stevensun1005/fuxi-pdf/pulls)。报告问题时附上系统、成品类型、页数与语言选择和可公开的最小样例。

```sh
python -m pip install -r requirements-dev.txt
python tools/check_package.py               # 元数据、Markdown 链接与许可文件
python -m unittest discover -s tests        # 单元测试
```

CI 在 Python 3.11 和 3.13 上还会核对 6.033 示例与单页 cheatsheet 的覆盖台账、逐页精讲的知识点认领、公式纸详解的原公式与位置，以及模拟卷题目卷与详解的题号、分值和数字是否一致，完整命令见 [validate.yml](.github/workflows/validate.yml)。修改时保持中英文 README 一致；改示例时同步更新源稿、PDF、预览和许可说明。Skill 本身的规则在 [SKILL.md](SKILL.md) 和 [references/](references/)。

## 许可与署名

| 内容 | 许可 |
| --- | --- |
| Skill 指令、模板与代码 | [MIT](LICENSE) |
| MIT 6.033 第 14 讲示例：课件公开适配版、讲解、PDF 与预览 | [CC BY-NC-SA 4.0](licenses/MIT-OCW-demo-LICENSE.md) |
| MIT 18.06SC 示例：单页 cheatsheet、考场公式纸、模拟卷题目卷与详解的源稿、PDF 与预览 | [CC BY-NC-SA 4.0](licenses/MIT-OCW-math-LICENSE.md) |

课程素材不因仓库代码采用 MIT 而改变许可。本项目与 MIT 及课程教师无隶属或背书关系；字体文件不随仓库分发。全部来源见 [references/sources.md](references/sources.md)。
