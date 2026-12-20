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

复制 [mock-exam.tex](../assets/latex/mock-exam.tex)（XeLaTeX，编译两遍：封面的题号分值表和 Page n of N 第二遍才对）到任务目录后编辑。题目卷照学校考卷样式排（用户要求“和学校考卷一模一样”）：

- **封面**：左上照片框和圆角信息框（竖排座位码、学号/名/姓小字、大字考场、字母间带空格的等宽 userid），右上二维码与文字校名，下面 Examination / 卷名 / 学期 / 课号 / Closed 或 Open Book / 允许携带物（自动换行），左侧 Time、Exam ID、Sections、Instructors；横线下是课程全名、Last/First Name 填写线、Questions–Points–Score 表、Instructions（Times 小字圆点列表）。只用文字校名，不复制校徽，也不印学校版权行——这是练习卷不是官方卷。
- **每页**：页眉左侧小字卷名，右侧 userid 圆角框和小二维码；页脚左两行“课程 学期 卷名 / userid · 姓名 · practice paper”，右侧 Page n of N；卷末按课程公告放 Extra Space 页。
- **题目**：正文 Times、公式 Computer Modern；题头 `[分值] 题号.`，小问 `(a) [分值] 题干`，作答处只留空白、不画框；2×2 表、SAS 输出、寿命表等数据用 `datatable` 三线表对齐，不要一行行居中。
- **署名**：写给谁做就写谁（`\examuser{userid}{名}{姓}`）；没说就问，不用用户自己的名字；不知道的学号、座位、考场用练习卷占位（SF1、PRACTICE），不编真实考场。二维码指向本 skill 的仓库。

| 宏 | 用法 |
| --- | --- |
| `\examuser{userid}{名}{姓}`、`\examstudentno{..}` | 考生署名（封面信息框、每页页眉页脚） |
| `\examseat{SF1}`、`\examroom{PRACTICE}{SAMPLE FINAL}` | 座位码、考场（练习卷用占位） |
| `\examterm{..}`、`\examkind{Sample Final 1}`、`\exambook{Closed Book}` | 学期、卷名、开闭卷 |
| `\examfulltitle{..}`、`\examid{..}`、`\examsections{..}`、`\examinstructors{..}` | 课程全名标题与封面左侧信息 |
| `\examinstructions{\item .. \item ..}`、`\extraspacepages{N}`、`\schoolname{UNIVERSITY OF}{WATERLOO}` | 作答说明、卷末空白页数、文字校名 |
| `datatable` 环境 | `\begin{datatable}{lll} 表头 \\ \midrule 行 \\ \end{datatable}`：三线表 |

| 宏 | 用法 |
| --- | --- |
| `\coursename{...}`、`\setname{...}` | 课程名、套别（如 `Set A`；样卷写 `Sample Test`） |
| `\examtime{...}`、`\totalmarks{N}` | 时长、总分；不写时封面不印这一行 |
| `\officialtrue` | 时长、分值是官方的（如老师样卷上印的）才写；不写时封面在时长、总分后自动标“练习设计 / practice design, not official” |
| `\allowedaids{...}` | 允许携带什么（如 “One formula sheet (formulas only).”） |
| `\providedvalues{...}` | 考试会给的分位数或表值，印进封面 Instructions；也可以写进各题题干 |
| `\makecover` | 正文第一行，印学校考卷式封面；`\namelinefalse` 去掉姓名填写线 |
| `\skillqrfalse` | 去掉封面右上和每页页眉的二维码（默认印，指向本 skill 的仓库） |
| `\question{N}{M}{标题}` | 第 N 题，M 分；题号从 1 连续编；没有分值写 `\question{N}{}{标题}`，不印方括号 |
| `\subq{a}{M}` | 小问 (a)，M 分；不按小问给分时写 `\subq{a}{}` |
| `\papersection{...}` | 卷内分部标题（如 Section B / Part II），可以带分值说明，不算进任何一题 |

| `\answerspace{4cm}`、`\answerlines{6}` | 作答留白：不画框、不画横线（answerlines 按行高留白） |
| `choices` 环境 + `\choice` | 选择题，印 (A) (B) …（不带圆圈）；`\begin{choices}[2]` 两列 |
| `\candidatename[姓][名]{全名}`、`\candidateid{userid}` | 其他模板同一对宏，等同 `\examuser` 的姓名和 userid；名字从哪里来见下文“谁的名字” |

模板里的 3 题（含一道选择题、一道分小问的题）和 sheet-solutions.tex 里的 3 题详解是一对，可以照着写，两份合起来能通过 `check_mock_exam.py`。

- **封面**写清：课程与套别、时长、总分、允许携带什么（如“一张公式纸”）、作答说明；考试会给的分位数或表值（如 `qt(0.975, 8)`）用 `\providedvalues` 印在封面，或写在题内；自编卷在封面下加一行“自编练习，不是官方试题”。卷尾说明（如“附公式纸两页”）也写在封面，不写在最后一题之后，否则会算进最后一题。题目卷和详解都是练习、不带进考场，默认带指向本 skill 的二维码；用户不要，或说要把这份带进考场时，写 `\skillqrfalse`。题干和它的第一个小问不能拆到两页。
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
- **标明去哪里找**：同一任务做了公式纸和考点册时，每题开头写“公式在：公式纸 正面/反面 §节号 节名；讲解在：考点册 考点编号 标题（p.页码）”，页码从最终版 PDF 读，不手填；考场只发官方公式页、不能带公式纸的课，改写“官方公式页上有没有这条公式（没有就要背）”。
- 详解的每页页眉页脚同样署考生 userid 和姓名。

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

题目卷模板本身就是学校考卷版式。用户交来本校考卷（封面或某几页的照片、PDF，或一份往年卷、样卷）时，在这个版式上逐个元素对照原卷调整，不是“差不多像”。

1. **列清单**：先看原卷，把格式元素逐条写进蓝图，例如：照片框与考生信息框（座位码、学号、姓名、考场、userid）；右上二维码与学校名、Examination / 卷名 / 学期 / 课号；开闭卷与允许携带；Time / Exam ID / Sections / Instructors 各行；横线；课程全名标题；Last / First Name 栏；Questions / Points / Score 表；Instructions；页眉；页脚（如左两行、右 “Page n of N”）；题头写法、分值写法、作答空间、字体字号与行距；卷末 Extra Space 页数。
2. **对应到宏**：清单每一项对应上表的一个宏；标签文字与原卷不同（如 “Aids Allowed:”“Student Number”）就直接改模板里 `\makecover` 的字；原卷没有的元素不印。题头用词按原卷。
3. **编译后并排比对**：XeLaTeX 编到 log 里没有 “Rerun” / “Label(s) may have changed” 为止（分值表和 Page n of N 第二遍才对），把第 1 页和任一题目页渲染成图，与原卷并排看位置、顺序、粗细、字号和页脚，差的改到尽量一致。确认第 1 页装下整个封面，最后一页页脚是 “Page N of N”（N 等于 PDF 页数），封面上的允许携带说明在右栏内换行、不出页边。
4. **交付说明列出照搬了什么、没照搬什么**：例如“照搬：信息框、右上信息块、开闭卷行、时间各行、标题行、姓名栏、分值表、说明、页脚两行与页码；没照搬：校徽（用文字校名）、考试编号与座位号（练习占位）、官方二维码与条形码；另加：练习标记；二维码换成 fuxi-pdf 的”。

**限度**（照搬格式，不冒充官方）：

- 不放学校校徽图片，除非用户提供了图片文件；否则用文字写学校名。
- 不抄真实考试编号、座位号、条形码或官方二维码、考生照片，也不放其他学生的信息：这些栏留空，或用选定那个人自己的信息。
- 保留一处小而可见的练习标记（默认在页眉 “practice copy” 和页脚 “practice paper”、Instructions 最后一条），不能删。
- 自编的模拟卷不写学校版权：原卷的 “© University …” 一行换成 “Practice exam prepared with fuxi-pdf”。只有题目本身就是用户交来的样卷原题时，才保留原题措辞和原卷自己的版权行，在页脚注明 “retyped for practice with fuxi-pdf”。
- 本 skill 的二维码照常保留（默认开）：封面右上约 1.85 cm，每页页眉右上 userid 框旁约 1 cm，扫出来是本 skill 的仓库 https://github.com/stevensun1005/fuxi-pdf。只借位置，不抄官方码的内容，也不做成官方码的样子。用户不要时 `\skillqrfalse`。
- 时长等不是官方公布的，自动标 “练习设计 / practice design”；官方的加 `\officialtrue`。

**谁的名字**（题目卷封面和页脚）：

- 依次取：用户明说的名字（“做给朋友 Alex Chen”“put NAME on it”）；否则是用户交来的本人考卷或样卷上印的姓名和 user id；都没有就留空（封面空线，页脚不印名字）。
- 不从账号邮箱、git 配置、文件路径或以前的会话里猜名字。
- 用 `\examuser{userid}{名}{姓}`，或其他成品同一对宏 `\candidatename[姓][名]{全名}`、`\candidateid{..}` 设置；模板默认印占位 userid / First / Last，不知道名字时写 `\examuser{}{}{}` 留空；名字只出现在用户的输出目录，不写进公开仓库或示例（示例只用虚构的 Alex Chen / a2chen）。

示例：[mock-exam.pdf](../examples/formula-sheet/mock-exam.pdf) 是 6 题的学校考卷版式题目卷，课程和考生都是占位。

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
