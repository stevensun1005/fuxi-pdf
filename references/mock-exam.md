# 模拟卷与样卷详解

两种请求用本文件：

- **出模拟卷（流程 A）**：用户要模拟卷、“再出一套”、sample test、mock test、practice test，或完整复习包且已有足够考核资料。交付题目卷和独立的详解。
- **给样卷写详解（流程 B）**：用户交来一份老师发的样卷或往年卷（sample test、past paper），带或不带官方答案，要逐题详解。

和 `practice` 模式的分界：要一份**限时、有分值的整卷**，或给**一份现成的卷子**逐题写详解，用本文件；要按主题整理多份真题、做不限时的专项练习（“练习卷”“真题整理”“冲刺练习”），用 `practice`。说不清时一并问用户要不要时长和分值。cheatsheet 请求不扩张为试卷套装；其他模式只在用户要求时附加模拟卷。

## 开始前一次问齐

用户没说的，和语言、公式纸页数放在同一轮里问，不分几轮打断：

1. 题量、时长、总分（如 6 题 / 60 分钟 / 32 分）；
2. 题型：计算、证明、简答、选择，大致比例；
3. 范围：哪几讲或哪几章；
4. 语言：题目卷通常用考试语言，详解按 SKILL.md 的语言规则确认；
5. 考场能不能带公式纸，带的话用哪一张（用户的，或本技能做的）；
6. 要题目卷 + 详解，还是只要详解；
7. 出几套；
8. 有没有本校考卷（封面或页面的照片、PDF、往年卷）要照它的格式排，以及封面和页脚印谁的名字和 user id。用户不给名字就留空，不猜（见下文“谁的名字”）。

流程 B 题量、分值和措辞以样卷为准，只问语言、有没有官方答案、考场能否带公式纸，以及第 8 项。用户说“你决定”时按证据定，并写进蓝图。

## 流程 A：出模拟卷

### 1. 蓝图

先写 `mock-exam-blueprint.md`：范围、证据、题型、概念、难度与分值，逐题列出考点、来源讲次、预计用时和证据等级（Explicit / Observed / Inferred）。题型与权重依次依据 Revision/syllabus、往年题、Quiz/作业、课堂例题；优先原创变式，不照抄真题。没有官方时长、分值时标为练习设计。没有真题时写自编，不伪造学校、年份或题号。未决问题留在蓝图里，不虚报完成。

### 2. 题目卷 `mock-exam.tex`

复制 [mock-exam.tex](../assets/latex/mock-exam.tex)（XeLaTeX）到任务目录后编辑：

| 宏 | 用法 |
| --- | --- |
| `\coursename{...}`、`\setname{...}` | 课程名、套别（如 `Set A`；样卷写 `Sample Test`） |
| `\examtime{...}`、`\totalmarks{N}` | 时长、总分；不写时封面不印这一行 |
| `\officialtrue` | 时长、分值是官方的（如老师样卷上印的）才写；不写时封面在时长、总分后自动标“练习设计 / practice design, not official” |
| `\allowedaids{...}` | 允许携带什么（如 “One formula sheet (formulas only).”） |
| `\providedvalues{...}` | 考试会给的分位数或表值，封面印成一个框；不写就没有这个框 |
| `\makecover` | 正文第一行，印封面信息块；`\namelinefalse` 去掉姓名栏 |
| `\skillqrfalse` | 去掉封面姓名栏右边指向本 skill 的小二维码（默认印，见 SKILL.md“封面二维码”）；模板默认英文标签，中文卷删掉“本卷设置”里换英文标签的那行 |
| `\question{N}{M}{标题}` | 第 N 题，M 分；题号从 1 连续编；没有分值写 `\question{N}{}{标题}`，不印方括号 |
| `\subq{a}{M}` | 小问 (a)，M 分；不按小问给分时写 `\subq{a}{}` |
| `\papersection{...}` | 卷内分部标题（如 Section B / Part II），可以带分值说明，不算进任何一题 |
| `\renewcommand{\questionword}{Problem}` | 题头用词，默认 Question |
| `\answerspace{4cm}`、`\answerlines{6}` | 作答留白、横线 |
| `choices` 环境 + `\choice` | 选择题，印 (A) (B) … 与空圈；`\begin{choices}[2]` 两列 |
| `\candidatename{全名}`、`\candidateid{userid}` | 考生姓名和 user id，默认空：封面留空线、页脚不印；设了就印在封面姓名栏和每页页脚。封面有 Last Name / First Name 两栏时写 `\candidatename[姓][名]{全名}`。名字从哪里来见下文“谁的名字” |
| `\instructions{\item .. \item ..}` | 封面作答说明（两种封面共用）；不写用默认三条 |
| `\coverstyle{school}` | 照学校考卷的封面和页眉页脚（见下文“照学校考卷的格式”）；默认 `simple` 是上面的简单封面 |
| `\institution{..}`、`\examkind{Final}`、`\examterm{Fall 2026}`、`\coursecode{..}`、`\coursetitle{..}` | school 封面右上角信息块：学校名（文字，不放校徽）、考试类别、学期、课程代码；`\coursetitle` 用在标题行 |
| `\exammode{Open Book}` | 考试形式，加粗一行；下面一行印 `\allowedaids` 的说明句 |
| `\examdate{..}`、`\examtime{..}`、`\examid{..}`、`\examsections{..}`、`\instructors{..}` | 日期时间、时长（印作 Duration，非官方时标 practice design）、考试编号、班级、讲师；空的行不印。`\examid` 默认空，不抄真实编号，原卷有这一栏时写 `\examid{\blankfield}` 留空线 |
| `\covertitle{..}` | 横线下的课程标题行，默认 `\CourseCode\ (\ExamTerm): \CourseTitle: \ExamKind\ Exam` |
| `\practicenote{..}` | 标题下和页脚第二行的练习标记，默认 “Practice exam prepared with fuxi-pdf — not an official exam” |
| `\pointstable`、`\pointsperrow{10}`、`\pointstablefalse` | school 封面的 Question / Points / Score 表，按每个 `\question` 的分值经 `.aux` 自动生成，带 Total；第二遍编译才有，编到 log 里没有 “Rerun” 为止（见核验第 4 步）；每行最多 10 题，多了换行；设得比版心放得下的多（默认边距下 10）时自动减少并在 log 里写 “fuxi-pdf warning: \pointsperrow…”；`\pointstablefalse` 不印 |
| `\pointstablelabels{Question}{Points}{Score}{Total}` | 分值表的表头文字，默认第一项跟 `\questionword`；原卷写 “Problem / Marks / Mark” 时照改 |
| `\labelboxfalse` | 去掉 school 封面左上角的考生标签框（User ID / Name / Seat） |
| `\schoolhead{左}{中}{右}`、`\schoolfoot{左}{中}{右}` | school 样式的页眉（默认空）和页脚（默认左两行 “课程代码 学期 类别” / “姓名 (id) · 练习标记”，右 “Page x of N”）；改页脚时保留姓名和练习标记 |

模板里的 3 题（含一道选择题、一道分小问的题）和 sheet-solutions.tex 里的 3 题详解是一对，可以照着写，两份合起来能通过 `check_mock_exam.py`。

- **封面**写清：课程与套别、时长、总分、允许携带什么（如“一张公式纸”）、作答说明；考试会给的分位数或表值（如 `qt(0.975, 8)`）用 `\providedvalues` 印在封面，或写在题内；自编卷在封面下加一行“自编练习，不是官方试题”。卷尾说明（如“附公式纸两页”）也写在封面，不写在最后一题之后，否则会算进最后一题。题目卷和详解都是练习、不带进考场，封面（详解在标题下）默认各有一个指向本 skill 的小二维码；用户不要，或说要把这份带进考场时，写 `\skillqrfalse`。二维码让封面多占约 1.5 cm，加上或去掉后重新看一遍分页：题干和它的作答框不能拆到两页，放不下就把第 1 页的作答框略缩。
- **不放答案**：没有答案、提示答案的话、板书或评分点，也没有泄题的来源引用（如“见 Lecture 5 例 3”）。
- 留够作答空间；一道题尽量不跨页拆开。题目用考试语言，和详解里的题目原文框逐字一致。

### 3. 详解 `mock-exam-solutions.tex`

复制 [sheet-solutions.tex](../assets/latex/sheet-solutions.tex)。开头写“怎么读”，有公式纸时加位置总览表。每题依次是：

`\qhead{Question N　标题}{M marks}` → `qbox` 题目原文（与题目卷逐字相同）→ `\kd` 考点（有课件时末尾附来源讲次和页码，如“来源：Lecture 5 p.12”）→ `\how` 解题模板 → `board` 板书 → `eng` 考试语言答案框 → `\trap` 易错 → `\rub` 评分建议（非官方）。每题的难度和预计用时只记在蓝图里，不印进详解。

- 分小问写时用 `\qpart{a}{标题}`，字母要和题目卷里该题的 `\subq` 字母一一对应，一问都不能漏；也可以不用 `\qpart`，整题一起解。
- 选择题的 `qbox` 抄题干和全部选项，`eng` 里写答案字母和一句理由，`\trap` 说常见错选项错在哪里。
- **有公式纸**：每一步按 [公式纸对照详解](formula-sheet-solutions.md) 写“原公式（标位置）→ 代入值 → 代入计算”。
- **没有公式纸**：同一模板，`board` 里直接写 `align*` 步骤，一步一行、等号对齐、右侧短注；不用 `\fstep`、`\vals`、`\calc`。
- 解题模板写成下次能照着用的步骤；其他解法写明成立条件；评分点只是建议，不冒充官方评分。

## 流程 B：给样卷写详解

- **原样保留**：分值、措辞都按样卷，每题逐字抄进 `qbox`；`qbox` 里只放原题，不放别的。公式、图、表看原页图像核对，认不准的标出来。
- **题号与出处**：`\qhead` 从 `Question 1`（原卷叫 Problem 就写 `Problem 1`）起按原卷顺序连续编号；原卷题号和出处页写在 `\qhead` 的标题里，如 `\qhead{Question 3　Stratified sampling {\small[Sample Test p.2, Q3]}}{8 marks}`。不要把出处写进 `qbox`，否则出处里的页码、题号会被检查脚本当成题目数字。原卷分部分（Part A / Part B）或每部分重新编号时，照样从 1 连续编，原卷题号（如 B2）写在标题里，题目卷里用 `\papersection{Part B}` 印分部标题。
- **详解开头**：把模板标题下的“自编练习卷……练习设计”换成“<样卷名> 详解；题目、分值、时长按原卷，详解与评分建议不是官方答案”。
- **建议把题目重打成题目卷**（复制 `mock-exam.tex`，存为 `sample-test.tex`）：用户多一份干净的题目卷，`check_mock_exam.py sample-test.tex sample-test-solutions.tex` 也能核对两边题号、分值、小问和数字。重打只改排版，不改题：`\setname{Sample Test}`；时长、总分照原卷写并加 `\officialtrue`（不然会被标成练习设计）；原卷没写的就不写 `\examtime` / `\totalmarks`，封面不印这一行。
- **不编分值**：样卷没给分值就不补。题目卷写 `\question{N}{}{标题}`、`\subq{a}{}`，不写 `\totalmarks`；详解 `\qhead` 第二个参数写“分值未给出”。检查脚本这时跳过分值核对，其余照查，结果写“no marks given”。只有部分题有分值时照原卷写，脚本会报错，在核验记录里说明原因。
- **用户只要详解、不要重打的题目卷**：检查脚本没有题目卷可比，改为逐题对照原卷核对题号、小问和每个数字，并在核验记录里写明“未重打题目卷，人工对照”。
- **有官方答案或解答**：按它的方法写；我们的写法或结果不同时，在该题标出差异和理由，复算后仍不一致就两者都列出、交用户判断。不把我们的详解称为官方答案。
- **考场能带公式纸**：每一步都对照公式纸，纸上没有的公式按 formula-sheet-solutions.md 的“公式纸上没有的公式”处理。
- **超纲或题意不清**：超出课程范围、条件不足、疑似印错的题，标出来并写明按哪种理解来解，不默默猜。
- **隐私**：用户的样卷、重打稿和详解只放在用户的输出目录，不放进公开示例，不上传到外部服务。

## 照学校考卷的格式

用户交来本校考卷（封面或某几页的照片、PDF，或一份往年卷、样卷），模拟卷就照它的格式排：逐个元素照搬，不是“差不多像”。

1. **列清单**：先看原卷，把格式元素逐条写成一张短清单（写进蓝图），例如：左上考生标签框（User ID / Name / Seat）；右上学校名与 “Final Examination / 学期 / 课程代码”；考试形式行（Open Book）和允许携带的说明句；Date / Duration / Exam ID / Sections / Instructors 各行；一条横线；课程标题行（如 “COURSE (Term): Title: Final Exam”）；Last Name / First Name 栏；Questions / Points 表和 Total；Instructions 列表；页眉；页脚（如左 “COURSE Term Final” 加第二行、右 “Page x of N”）；题头写法、分值写法、作答空间、字体字号与行距。
2. **对应到宏**：用 [mock-exam.tex](../assets/latex/mock-exam.tex) 的 `\coverstyle{school}`，清单每一项对应一个宏（见上表）；封面标签文字与原卷不同（如 “Aids Allowed:”“Student Number”）就直接改模板里 `\schoolcover` 的字，分值表表头用 `\pointstablelabels`；原卷没有的元素不印（空的行自动不印，`\labelboxfalse`、`\pointstablefalse`、`\namelinefalse`）。题头用词按原卷（`\renewcommand{\questionword}{Problem}`）。
3. **编译后并排比对**：XeLaTeX 编到 log 里没有 “Rerun” / “Label(s) may have changed” 为止（分值表第二遍才出现，它把封面撑长时页数会变，通常要 3 遍；也可用 `latexmk -xelatex`），把第 1 页和任一题目页渲染成图，与原卷照片并排看位置、顺序、粗细、字号和页脚，差的改到尽量一致。看渲染图确认第 1 页装下了整个封面（含右上角二维码）、Q1 在第 2 页起，最后一页页脚是 “Page N of N”（N 等于 PDF 页数）。封面溢出时 log 里也有 “fuxi-pdf warning: the school cover runs onto page 2”，这时缩短说明、`\pointsperrow` 或间距，或 `\labelboxfalse`；但不能只看 log。姓名很长时标签框、姓名栏和页脚会自动缩小（`\fitwidth`），看渲染图确认还读得清。
4. **交付说明列出照搬了什么、没照搬什么**：例如“照搬：标签框、右上信息块、考试形式行、时间各行、标题行、姓名栏、分值表、说明、页脚两行与页码；没照搬：校徽（未提供图片，用文字校名）、考试编号与座位号（留空）、官方二维码与条形码；另加：练习标记；官方二维码的位置换成 fuxi-pdf 二维码”。

**限度**（照搬格式，不冒充官方）：

- 不放学校校徽图片，除非用户提供了图片文件；否则用文字写学校名。
- 不抄真实考试编号、座位号、条形码或官方二维码、考生照片，也不放其他学生的信息：这些栏留空，或用选定那个人自己的信息。
- 保留一处小而可见的练习标记（默认在标题下和页脚第二行：`\practicenote`），不能删。
- 自编的模拟卷不写学校版权：原卷的 “© University …” 一行换成 “Practice exam prepared with fuxi-pdf”。只有题目本身就是用户交来的样卷原题时，才保留原题措辞和原卷自己的版权行，写成 `\practicenote{© … (original copyright line) --- retyped for practice with fuxi-pdf}`。
- 本 skill 的封面二维码照常保留（默认开）。school 封面把它放在右上角、学校信息块右边，也就是原卷官方二维码通常所在的位置，大小相当（约 2.4 cm），下面两行小字 “Made with fuxi-pdf · scan to get the skill”；扫出来是本 skill 的仓库 https://github.com/stevensun1005/fuxi-pdf。只借位置，不抄官方码的内容，也不做成官方码的样子。原卷官方码在别处时，把 `\schoolcover` 里那一行 `\usebox\skillqrbox` 挪到对应位置。用户不要时 `\skillqrfalse`，右上角就只剩文字信息块。
- 时长等不是官方公布的，Duration 后自动标 “(practice design)”；官方的加 `\officialtrue`。

**谁的名字**（题目卷封面和页脚）：

- 依次取：用户明说的名字（“做给朋友 Alex Chen”“put NAME on it”）；否则是用户交来的本人考卷或样卷上印的姓名和 user id；都没有就留空（封面空线，页脚不印名字）。
- 不从账号邮箱、git 配置、文件路径或以前的会话里猜名字。
- 用 `\candidatename{..}` 和 `\candidateid{..}` 设置（其他成品也用同一对宏）；名字只出现在用户的输出目录，不写进公开仓库或示例（示例只用虚构的 Alex Chen / a2chen）。

示例：[mock-exam-school.pdf](../examples/formula-sheet/mock-exam-school.pdf) 是同一套 6 题的学校格式版，学校、课程和考生都是虚构占位。

## 核验

1. **题目与详解一致**：

   ```bash
   python scripts/check_mock_exam.py mock-exam.tex mock-exam-solutions.tex
   ```

   检查两边题号从 1 连续且题数相同；每题分值相同；小问分值加起来等于该题分值；`\totalmarks` 等于各题之和（整卷都没有分值时跳过这三项）；详解用了 `\qpart` 时字母和题目卷的 `\subq` 一一对应；题目卷里没有答案材料（`\fstep`、`\vals`、`\calc`、`\rub`、`\trap`、`\how`、`\kd`、`board`/`eng` 框，“参考答案”，以及后面带冒号的“答案：”“解答：”“解：”“答：”“Answer:”“Ans:”“Solution:”，不分大小写；填空题的“Answer: ____”不算）；每题题目里的数字和详解题目原文框里的数字相同（抓一边改了、另一边没改）。不带冒号的“答案”“Solution”字样它不报，要自己看。它也不能判断答案对不对、方法选得好不好、题目是否可解、选择题是否只有一个正确选项。
2. **有公式纸时**再跑 `scripts/check_sheet_formulas.py`（见 formula-sheet-solutions.md）。
3. **独立解答与复算**：另行把每题做一遍，看条件是否充足、图表与数值是否相符、选择题是否只有一个正确选项、题量与时长是否匹配；全部数值用脚本独立复算，脚本随源文件保存。
4. **编译并逐页看**：两份都用 XeLaTeX 编译，编到 log 里没有 “Rerun” / “Label(s) may have changed” 为止（一般两遍，school 封面的分值表撑长封面时三遍），核对最后一页页脚 “Page N of N” 的 N 等于 PDF 页数；重开 PDF 逐页看作答空间、分页、缺字和溢出，再对一遍题号、符号、小问和总分。

## 命名与多套

- 模拟卷：`mock-exam-blueprint.md`、`mock-exam.tex/pdf`、`mock-exam-solutions.tex/pdf`，复算脚本放在源文件旁。
- 再出一套：第一套是 Set A；新的一套用 `\setname{Set B}`，文件名 `mock-exam-setB.tex/pdf`、`mock-exam-setB-solutions.tex/pdf`，不覆盖前一套。可以换知识点也可以重复，在详解开头说明与前一套的重叠和不同。
- 样卷详解：`sample-test-solutions.tex/pdf`，重打的题目卷 `sample-test.tex/pdf`；有多份样卷时用原文件名区分（如 `<样卷名>-solutions.pdf`）。

## 示例

[题目卷](../examples/formula-sheet/mock-exam.pdf) 与 [详解](../examples/formula-sheet/solutions.pdf)：线性代数自编 6 题、共 32 分，时长是练习设计，可带一张只写公式的公式纸；详解每一步对照两张公式纸。 同一套题照学校考卷格式排的版本是 [mock-exam-school.pdf](../examples/formula-sheet/mock-exam-school.pdf)（`\coverstyle{school}`，虚构的 Example University，考生 Alex Chen / a2chen）。模板 [mock-exam.tex](../assets/latex/mock-exam.tex) 与 [sheet-solutions.tex](../assets/latex/sheet-solutions.tex) 是一对 3 题的小例子，含选择题和 `\qpart` 写法。
