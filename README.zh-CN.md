<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="docs/assets/banner.svg" alt="为了期末复习，我做了个 AI 助教。逐页精讲、快速做公式纸、参考样卷出新题。" width="100%">
</p>

<p align="center">
  <a href="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml"><img src="https://github.com/stevensun1005/fuxi-pdf/actions/workflows/validate.yml/badge.svg" alt="Validate skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/skill_%26_code-MIT-5240d8" alt="Skill and code: MIT"></a>
  <a href="references/sources.md"><img src="https://img.shields.io/badge/course_demos-CC_BY--NC--SA_4.0-5240d8" alt="Course demos: CC BY-NC-SA 4.0"></a>
  <img src="https://img.shields.io/badge/for-Codex_%C2%B7_Claude_Code-14162e" alt="For Codex and Claude Code">
</p>

<p align="center">
  <a href="examples/english/README.md">English examples</a> ·
  <a href="https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4">37s video</a> ·
  <a href="#安装">安装</a> ·
  <a href="#期末复习的三步">复习三步</a> ·
  <a href="#示例">示例</a> ·
  <a href="#使用">使用</a> ·
  <a href="#常见问题">常见问题</a> ·
  <a href="#许可与署名">许可</a>
</p>

**fuxi-pdf 是一个帮你准备考试的开源 Skill，可以在 Codex 和 Claude Code 里用。**

老师花了十分钟讲一张图，课件上却只留下几个箭头。到了考试周，我盯着那张图，怎么也想不起来中间那一步是怎么推出来的。好不容易看懂了，又花了一晚上抄公式、调边距，连一道题都还没练。

这就是我做 fuxi-pdf 的原因。你可以单独用它讲一页课件，也可以把同一门课的讲义、作业和样卷交给它，做一整套复习资料。

## 期末复习的三步

### 01　像上课一样，逐页讲明白

把 PDF 或 PPTX 课件交给助手。**每页上半部分放原课件，下半部分接着讲**，图里的箭头逐个解释，公式中间跳过的步骤逐行补齐，抽象的地方用数字算一遍。

比如 [MIT 6.033 第 14 讲的第 12 页](examples/input/demo-slides.pdf#page=12) 里，为什么写入不同的数据盘也会排队？顺着图上的箭头看，两次写入都要更新**同一块校验盘**。这就是 RAID 4 的写入瓶颈。

[看逐页精讲](examples/output/slide-walkthrough.pdf#page=12) · [看中文解释和英文答题句](examples/output/exam-reference.pdf)

### 02　快速做一页 Cheat Sheet，把时间留给刷题

如果考试只让带一页纸，告诉助手「一页、英文为主、按题型排」就行。分栏、字号和边距交给它。复习时按**主题**看知识点，做题时按**题型**查公式。比如看到 `A = LU`，翻到题型版的 **L1**，就能找到第一步用的消元公式。

[看单页 Cheat Sheet](examples/compact-math/cheatsheet.pdf) · [按主题排](examples/formula-sheet/formula-sheet.pdf) · [按题型排](examples/formula-sheet/formula-sheet-bytype.pdf)

### 03　参考老师的出题习惯，再做一套 Sample Test

把**考试范围、老师的样卷或往年卷、平时作业**一起附上。先看老师偏重解释还是计算、一道大题通常拆几问、每问占几分，再按这些特点设计新题。只有讲义时，就按讲义出自编练习，明确标出哪些题型和分值是练习设定。

先打开不带答案的试卷，计时做完再看独立详解。线代示例的第一题共 6 分，分成三问，分别是 LU 分解（2 分）、解方程（3 分）和求行列式（1 分）。卡在第一步？详解会指回刚才那张公式纸的 **第 1 面 / L1**。

[打开自编试卷](examples/formula-sheet/mock-exam.pdf) · [对答案，查公式位置](examples/formula-sheet/solutions.pdf)

### 复制这段，试一次完整复习

[安装](#安装)后，附上课件和样卷，把下面这段发给 Codex 或 Claude Code。按你的考试规定修改纸张和语言要求。

```text
用 fuxi-pdf 帮我准备期末考试。请按这次考试范围做三件事。
1. 假设我没上过这门课。每页保留原课件，下面用中文讲清图、公式和例子，保留英文术语。
2. 做一页 Letter 横向 Cheat Sheet，英文为主，按题型编号。每块按解题顺序排公式，标出适用条件。
3. 参考老师的样卷和作业，按相近的题型、难度和分值出一套新的英文模拟卷。
   题目和详解分成两份 PDF。详解用中文推导，给出英文答题句，并标出每步公式在纸上的编号。
```

[查看其他用法](#使用) · [对比四种 PDF](#四种成品) · [了解如何检查漏页和公式](#质量怎么保证)

## 示例

**想看全英文版？** [37 秒英文视频](https://github.com/stevensun1005/fuxi-pdf/raw/refs/heads/main/examples/english/demo.mp4) · [英文示例与源稿](examples/english/README.md)

| 英文逐页精讲 | 英文考点册 | 英文速查纸 | 英文模拟卷与详解 |
| --- | --- | --- | --- |
| [15 页](examples/english/slide-walkthrough.pdf) | [8 页](examples/english/exam-reference.pdf) | [单页](examples/english/cheatsheet.pdf) | [试卷](examples/formula-sheet/mock-exam.pdf) · [详解](examples/english/solutions.pdf) |

下面全部取自 MIT OpenCourseWare 公开课程，是独立编写的学习资料，不是官方答案。

### 逐页精讲 + 详细参考册 · MIT 6.033 第 14 讲（容错与 RAID）

15 页课件 → 15 页中文逐页精讲（116 个知识点全部讲到）+ 18 页中英双语参考册（7 个考点、14 道自编短答、5 个附录、目录与索引）。

| 逐页精讲 · 原页 12：RAID 4 | 参考册 · 第 4 页：可用性换算 |
| --- | --- |
| ![逐页精讲预览](docs/assets/walkthrough.png) | ![双语参考册预览](docs/assets/exam-reference.png) |

[课件](examples/input/demo-slides.pdf) · [逐页精讲](examples/output/slide-walkthrough.pdf) · [参考册](examples/output/exam-reference.pdf) · [示例说明](examples/README.zh-CN.md)

### 公式纸 + 模拟卷 · MIT 18.06SC 线性代数

**单页 cheatsheet**：21 份讲义摘要压进 1 个 Letter 横向页面，20 个主题，英文为主、4 处难点补中文。
[PDF](examples/compact-math/cheatsheet.pdf) · [源稿与取舍](examples/compact-math/README.md)

![英文为主的单页线性代数 cheatsheet](examples/compact-math/preview-english.png)

**只能带公式进考场时**，同一组公式可以按 15 个主题排，也可以按 13 个题型排。两版各占一面，高亮版和普通版的公式位置相同。

[按主题版](examples/formula-sheet/formula-sheet.pdf) · [题型版](examples/formula-sheet/formula-sheet-bytype.pdf) · [高亮版与源稿](examples/formula-sheet/README.md)

![按主题版（左）与题型版（右）公式纸的高亮版](examples/formula-sheet/preview-sheets.png)

### 做完模拟卷，怎么回到公式纸上查漏补缺？

[这套自编练习卷](examples/formula-sheet/mock-exam.pdf)有 6 道大题，共 32 分，封面考生 Alex Chen 为虚构人物。计时做完，再打开[独立详解](examples/formula-sheet/solutions.pdf)。以第 3 题第 (b) 问的最小二乘拟合为例，黄色框中先写原公式，下方再代入数值。看框的右下角，同一个公式在主题版的**第 3 栏**，也在题型版的 **P3**。

[![最小二乘拟合的详解，标有主题版第 3 栏和题型版 P3 的位置](examples/formula-sheet/preview-solutions.png)](examples/formula-sheet/solutions.pdf)

## 安装

在终端里打开 Claude Code 或 Codex，把下面整段粘贴发给它。两个助手用同一段话：它会自己判断装到哪里，装好依赖，检查排版工具和字体，缺什么先问你再装。

```text
请帮我安装 fuxi-pdf 这个 skill：https://github.com/stevensun1005/fuxi-pdf
命令都由你在终端里运行，按下面的步骤做：
1. 确定 skills 目录：你是 Claude Code 就用 ~/.claude/skills；你是 Codex 就用 $CODEX_HOME/skills，没设 CODEX_HOME 时用 ~/.codex/skills。Windows 上 ~ 指 %USERPROFILE%。
2. 目标目录是 <skills 目录>/fuxi-pdf。不存在就把上面的仓库 git clone 到这里；已存在且就是这个仓库，就 git pull 更新；里面有本地改动或不是这个仓库，先停下来告诉我，不要覆盖或删除。
3. 在这个目录里运行 python -m pip install -r requirements-dev.txt（python 不可用就换 python3 或 py）。
4. 检查排版工具：先看 xelatex --version，没有再看 typst --version；再看有没有中文字体（SimSun、Noto Sans CJK SC、Microsoft YaHei 任一个即可）。缺什么就告诉我该装什么、大概多大，等我同意再装，不要自己装系统软件。
5. 运行 python tools/check_package.py，确认输出 PASS。
6. 最后告诉我装在哪个目录、哪些检查通过、还缺什么，并提醒我新开一个会话后才能用。
```

以后要更新，把同一段再发一次（它会 `git pull`）。没有 XeLaTeX 或 Typst 时，也可以只要 Markdown 版。

## 使用

在放课件的文件夹里打开 Claude Code 或 Codex（也可以直接在对话里附上文件），复制下面任一段，改掉尖括号里的内容后发给它。两个助手用同一段话：说到 “fuxi-pdf” 就会调用这个 skill。有 syllabus、考试范围、纸张规定、往年题，一起给，重点会更准。

**一整套：公式纸 + 考点册 + 两套模拟卷**

```text
用 fuxi-pdf skill，用 <这门课的讲义> 做三样：一张正反面公式纸（只放公式）、知识点总结精讲（考点册）、两套 sample final 配详解。考试信息：<日期、时长、闭卷、可带一张公式纸、计算器>。模拟卷照学校考卷格式，封面和页脚写 <名字>（userid <id>）；详解写明公式在公式纸哪一节、讲解在考点册哪一页。
```

**逐页精讲**

```text
用 fuxi-pdf skill，把 <slides.pdf> 做成逐页精讲：原页在上，下面像老师讲课一样把每个知识点讲透，公式写成板书。中文讲解，保留英文术语。
```

**一页公式纸**

```text
用 fuxi-pdf skill，把 <这些材料> 整理成一页 Letter 横向公式纸。英文为主，只在易混处补中文；多栏、窄边距、黑蓝红三色，不要页脚。
```

**只准带公式的考场公式纸**

```text
用 fuxi-pdf skill，考试只准带一张正反面、只能写公式的公式纸。按题型排，做普通版和高亮版。
```

**详细参考册**

```text
用 fuxi-pdf skill，把 <第 1–8 讲> 做成不限页的详细参考册：按考点组织，完整中英双语，先中文讲机制，再给英文答题句，带目录和索引。
```

**模拟卷和详解**

```text
用 fuxi-pdf skill，按 <第 1–8 讲> 出一套模拟卷：<6> 道计算题、<90> 分钟、总分 <50>，考场可带一张公式纸。题目卷不带答案，详解另出一份，每步标出用的是公式纸上哪条公式。
```

**照学校考卷的格式出 sample final**

```text
用 fuxi-pdf skill，照 <exam-cover.jpg> 这份学校期末考卷的格式出一套 sample final，封面和页脚写 <名字>（user id <id>）。封面、标题行、分值表、说明和页脚逐项照搬，不放校徽和真实考试编号，原卷二维码的位置放 fuxi-pdf 的二维码；详解另出一份。
```

不写名字时：交来的是你自己的考卷，就用上面印的姓名和 user id；否则留空。

**给老师发的样卷写详解**

```text
用 fuxi-pdf skill，<sample-test.pdf> 是老师发的样卷，帮我写逐题详解。题号和分值按原卷；每步对照我的公式纸 <formula-sheet.pdf>，标出公式在纸上的位置；英文答题句。
```

**从零开始学**

```text
用 fuxi-pdf skill，我要从零学这门课。学习册：原课件在上、中文精讲在下，每页都讲，加具体例子。参考册：不限页数，完整中英双语。
```

没说清的选项，它会在开始前一次问齐，已经说了的不再问：

| 选项 | 可选 |
| --- | --- |
| 公式纸页数 | 一页 / 两页（正反面）/ 不限页（即详细参考册） |
| 语言 | 英文为主 / 中文解释较多 / 完整中英双语；每份成品可以不同 |
| 公式纸排法（一页 / 两页时） | 按主题 / 按题型 / 两种都做 |
| 模拟卷 | 题量 / 时长 / 总分 / 题型与范围 / 出几套 / 能否带公式纸 / 题目卷 + 详解，或只要详解；有学校考卷就照它的格式；封面印谁的名字 |

默认交付到当前目录的 `outputs/复习pdf-<课程名>/`（中间文件在 `work/`，也可以指定位置）：PDF、对应的 `.tex` 或 `.typ` 源稿、`coverage.csv`（每张源页去了哪里）和 `coverage-report.md`（压缩、省略和核对情况）。

## 四种成品

助手负责读材料、写讲解和出题，Skill 提供模板和检查脚本。除 PDF 外，还可以保留可编辑的 `.tex` 或 `.typ` 源稿，以及记录原始页码的来源台账。

| 成品 | 适合 | 样子 | 示例 |
| --- | --- | --- | --- |
| **逐页精讲** | 想弄懂每页课件讲了什么 | 原页在上，下面像老师讲课一样逐个知识点讲透；图、公式、例子都讲到，公式写成一步一行的板书。默认是适合屏幕阅读的长页，要打印可指定 A4 / Letter | [15 页 PDF](examples/output/slide-walkthrough.pdf) |
| **公式纸** | 考场只准带一两页 | 一页或正反两面，多栏三色密排，可按考试规定**只放公式**；按主题或按题型排，出普通版和高亮版；深蓝深红、笔画加粗，黑白打印也清楚 | [单页](examples/compact-math/cheatsheet.pdf) · [考场公式纸](examples/formula-sheet/formula-sheet.pdf) |
| **详细参考册（考点册）** | 系统复习、开卷查阅 | 按考点组织，保留推理、对比、例子和答题句；可带目录和索引 | [18 页 PDF](examples/output/exam-reference.pdf) |
| **模拟卷 + 详解** | 考前练手 | 学校考卷版式的题目卷（不带答案）+ 独立详解；每题写明公式在公式纸哪一面哪一节、讲解在考点册哪一页 | [题目卷](examples/formula-sheet/mock-exam.pdf) · [详解](examples/formula-sheet/solutions.pdf) |

只要一种就只做一种，也可以一次做一整套（例如公式纸 + 考点册 + 两套模拟卷）。另外还能做完整复习包（三册 + 课程图）、章节笔记（概念、公式、方法、例题、练习、复盘）和按题型整理的练习卷；手上有老师发的样卷或往年卷，也可以只让它写逐题详解。

### 考试只准带公式时

- **只放公式**：能写成公式、不等式、箭头关系或小对照表的都不写句子，必须有的文字是几个词的短语。不放例题、算例区和代入数字的计算，考试会给的临界值表也不放（你要就放）。空间有余就补公式（SE / CI、检验统计量、换算、恒等式、适用条件），不靠放大字号填满。
- **条件跟着公式**：适用条件用红色写在公式前面，符号、分母、自由度不省。
- **两种排法**：按课程主题排；或按题型排，每种题型一个块，块里按解题顺序放齐要用的公式。两种可以都做，公式逐字相同。
- **黑白打印够深够粗**：蓝用深海军蓝、红用深酒红、正文纯黑，蓝红公式另描一圈同色细边加粗；字宽不变，所以页数和详解里标的位置都不变。
- **高亮版**：同一份源稿加荧光底色，和普通版逐字同位。
- 考试规定公式纸要手写时，这份 PDF 是照抄的底稿。

### 模拟卷与详解

- **题目卷就是学校考卷版式**：照片框和 userid 信息框、Examination / 卷名 / 学期 / 课号、开闭卷与允许携带、题号分值表、Instructions；每页页眉印 userid，页脚印课程、卷名和 Page n of N；卷末留 Extra Space 页。作答处只留空白，不画横线；选择题印 (A) (B) (C) (D)，前面不带圆圈。
- **照你学校的卷子排**：交来本校考卷的封面或几页（照片、PDF、往年卷），会逐项对照调整封面、页眉页脚和页码。不放校徽和真实考试编号，原卷官方二维码的位置换成本 skill 的二维码（扫出来是本仓库），并留一个练习标记。
- **印谁的名字**：只按顺序取：你明说的名字和 userid > 你交来的本人考卷或样卷上印的 > 留空。不会从账号、路径或以前的对话里猜，公开仓库里也不写真实姓名。
- **详解告诉你去哪里找**：每题开头写“公式在：公式纸 正面/反面 §节；讲解在：考点册 第几条（p.页码）”。有公式纸时每一步先抄纸上的原公式、标出位置，再代数字；接着是考试语言的答题句、易错点和评分建议（非官方）。
- 题量、时长、总分、题型、范围、出几套都可以指定；没有官方数据时标为“练习设计”。

### 所有成品

- **公式一律真数学排版**：正文里的变量也写成 $O(n\log n)$、$\sum_i x_i$、$x\le y$ 这样的数学，不写 `O(n log n)`、`x^2`、`<=` 这类纯文本；CS 课的复杂度、概率、集合同样如此。公式的底色和所在框一致，不露白块。
- **二维码**：不带进考场的成品（精讲、复习包、笔记、练习卷、模拟卷与详解）封面印一个指向本仓库的小二维码；公式纸和详细参考册不印。不想要可以让它去掉，见[常见问题](#常见问题)。

## 质量怎么保证

- **每页有去向**：每张源页登记为已覆盖、重复、行政页或空白页（后三种写明理由），还有未决的页就不算完成；限页版写明省略了什么。
- **逐点不漏讲**：逐页精讲先把每页的标题、bullet、图、公式、例子列成知识点，脚本检查每个点都有讲解，再回原页逐个复核。
- **公式带条件、排成数学**：保留符号、单位和适用前提；推导和计算写成一步一行的板书；脚本扫描每份 `.tex`，查出纯文本冒充的公式。
- **详解对得上**：脚本核对详解里每条原公式与公式纸逐字相同、标的面和栏对得上；题目卷和详解的题号、分值、小问和题中数字一致，题目卷里没有答案。答案本身另行独立复算。
- **成品真的看过**：编译后渲染每一页，检查缺字、公式、表格、重叠和打印尺寸；公式纸另按灰度看一遍黑白打印的效果。
- **重点有依据**：区分老师明说的、从题目看出的和整理者推断的；自编题不冒充真题。

各示例的核对过程见 [验证记录](docs/validation.md)。

## 常见问题

<details>
<summary><strong>一页装不下怎么办？</strong></summary>

按全部主题分配空间，先删解释性文字，留下有依据的重点、公式条件和关键方法，并写明省略了什么。不会悄悄加页、截断公式或无限缩小字号。想要完整讲解，可以另做逐页精讲或参考册。

</details>

<details>
<summary><strong>公式纸上为什么没有例题和数字？</strong></summary>

公式纸的每一寸都留给公式：考场上缺的是记不住的公式和条件，不是算过的例子。例题和完整算法放在详解和考点册里，详解会指回公式纸上对应的那一节。要临界值表或某道例题，直接说就会放。

</details>

<details>
<summary><strong>黑白打印会不会太淡？</strong></summary>

不会。公式纸的蓝和红都用很深的颜色，公式笔画另外加粗，交付前按灰度检查过。打印时选 100% 实际大小，不要“适合页面”。

</details>

<details>
<summary><strong>扫描件、公式很多的课件能处理吗？</strong></summary>

取决于助手能用的 OCR 和渲染工具。公式、图和版面关系会看原页图像核对；认不准的内容标为未决，不凭空补全。

</details>

<details>
<summary><strong>做好的资料能带进考场吗？</strong></summary>

以你的考试规定为准：能不能带、几页、单面还是双面、要不要手写，都按你提供的规定来。“不限页”只是篇幅选择，不代表考试允许；规定要手写时，公式纸 PDF 是照抄的底稿。

</details>

<details>
<summary><strong>成品封面上的二维码是什么？能去掉吗？</strong></summary>

扫码打开本仓库，旁边印着“用 fuxi-pdf 制作”和网址，方便看到资料的人拿到这个 skill。精讲等成品只印在封面或第一页，约 2 cm；模拟卷照学校考卷的位置印在封面右上和每页页眉。公式纸、单页 cheatsheet、详细参考册不印，你说要带进考场的资料也不印。不想要就说“不要二维码”，它会去掉（LaTeX 源稿里是 `\skillqrfalse`）。

</details>

## 参与开发

问题和建议请提 [Issue](https://github.com/stevensun1005/fuxi-pdf/issues)，也欢迎 [Pull Request](https://github.com/stevensun1005/fuxi-pdf/pulls)。报告问题时附上系统、成品类型、页数与语言选择和可公开的最小样例。改完后把下面这段发给 Claude Code 或 Codex，让它跑一遍和 CI 相同的检查：

```text
在这个 fuxi-pdf 仓库里先运行 python -m pip install -r requirements-dev.txt，再按 .github/workflows/validate.yml 的顺序运行其中每一条检查命令，最后告诉我哪些没通过、原因是什么。
```

CI 在 Python 3.11 和 3.13 上检查：元数据与链接、单元测试、两个示例的覆盖台账、逐页精讲的知识点认领、公式纸详解的原公式与位置（普通版和高亮版各一次）、模拟卷题目卷与详解的题号、分值和数字，以及所有 `.tex` 正文里有没有纯文本冒充的公式（`scripts/check_inline_math.py`）。

| 目录 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | Skill 的入口和总规则 |
| [references/](references/) | 各成品的详细做法（逐页讲课、公式纸、模拟卷、质量门槛等） |
| [assets/](assets/) | LaTeX / Typst / Markdown 模板（讲义、公式纸两种排法、模拟卷题目卷、对照详解、笔记） |
| [scripts/](scripts/) | 交付前的检查脚本 |
| [examples/](examples/) | 三个公开示例的源稿、PDF 和预览 |

修改时保持英文 `README.md` 和中文 `README.zh-CN.md` 一致。改示例时同步更新源稿、PDF、预览和许可说明。

## 许可与署名

| 内容 | 许可 |
| --- | --- |
| Skill 指令、模板与代码 | [MIT](LICENSE) |
| [英文 PDF、源稿、预览和演示视频](examples/english/README.md) | [CC BY-NC-SA 4.0](examples/english/README.md#demo-and-credits) |
| MIT 6.033 第 14 讲示例：课件公开适配版、讲解、PDF 与预览 | [CC BY-NC-SA 4.0](licenses/MIT-OCW-demo-LICENSE.md) |
| MIT 18.06SC 示例：单页 cheatsheet、考场公式纸、模拟卷题目卷与详解的源稿、PDF 与预览 | [CC BY-NC-SA 4.0](licenses/MIT-OCW-math-LICENSE.md) |

课程素材不因仓库代码采用 MIT 而改变许可。本项目与 MIT 及课程教师无隶属或背书关系；字体文件不随仓库分发。全部来源见 [references/sources.md](references/sources.md)。
