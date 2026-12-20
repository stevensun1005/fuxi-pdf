# 发布版验证记录

## 2026-12-20：公式纸黑白打印要够深够粗

用户反馈公式纸大多黑白打印，蓝、红打出来太浅。两份公式纸模板与三份示例（`formula-sheet`、`formula-sheet-bytype`、`compact-math/cheatsheet`）的蓝改为 `072A6C`、红改为 `8A0016`（compact 的灰 `5A5A5A` → `3A3A3A`）；`\B`、`\R` 给字形描 0.22 pt 同色边加粗：pdfLaTeX 用 `pdfrender`，XeLaTeX 用 `\special{pdf:literal direct 2 Tr 0.22 w}`。描边不改字宽：在测试文档里同一段的盒子宽度相同（76.5089 pt），四张公式纸与单页示例重编后仍各 1 页，换行与分栏不变。`references/compact-cheatsheet.md` 写进这条规则。`preview-sheets.png` 按原构图重生成（用旧 PDF 按同法重建与旧图逐像素相同），compact 两张预览重生成、`validation.md` 哈希更新。灰度渲染对比：旧版蓝色公式呈浅灰，新版明显更深更粗。

## 2026-12-20：公式纸只放公式

用户在 STAT 337 公式纸上看到 W1–W8 算例区和各节里代入数字的计算后，要求公式纸只放公式。`SKILL.md` 与 `references/compact-cheatsheet.md` 改为：公式纸不放例题、算例区或代入数字的计算，考试会给的临界值表也不放（用户要时除外）；空余空间补公式（SE/CI、检验统计量、换算、恒等式、适用条件），不补例题、不放大字号；模拟卷详解引用公式纸时只指向公式节。仓库自带的示例公式纸里没有算例，无需改动。

## 2026-12-20：题目卷默认就是学校考卷版式

用户要求题目卷与他们正在用的 sample final 版式“一模一样”，并指出模板上不要横线、选项前不要圆圈。`assets/latex/mock-exam.tex` 因此只保留一种版式，不再有 `\coverstyle{simple|school}` 两种封面：

- 封面：照片框与圆角考生信息框（竖排座位码、学号、名、姓、考场、字母间带空格的 userid），右上二维码与文字校名，Examination / 卷名 / 学期 / 课号 / 开闭卷 / 允许携带（右栏内换行），Time / Exam ID / Sections / Instructors，横线下课程全名、Last / First Name、由各题 `\question` 经 `.aux` 汇总的 Questions / Points / Score 表、Instructions。
- 每页页眉右上 userid 框与约 1 cm 的二维码，页脚左两行署名、右 Page n of N，卷末 Extra Space 页；题头 `[分值] 题号.`，小问 `(a) [分值]`，作答处只留空白（`\answerlines` 也只留行高空白），选项印 (A)(B)(C)(D) 不带圆圈，数据用三线表 `datatable`。
- 12-16 加的 `mock-exam-school.tex/pdf` 示例和它的测试删掉，`examples/formula-sheet/mock-exam.tex/pdf` 改用新模板重编（7 页）。`\candidatename[姓][名]{全名}`、`\candidateid{..}` 保留，与 `\examuser` 等价。

检查：单元测试全部通过（含逐页解码题目卷二维码），`check_mock_exam.py` 模板对与示例对 PASS，`tools/check_package.py` PASS；模板与示例都用 XeLaTeX 编两遍、渲染看过封面和题目页。

## 2026-12-16：照学校考卷格式出卷、封面与页脚姓名、公式一律用数学排版

仓库作者在另一次会话里给朋友做 sample final 和 CS、数学公式纸后，要求把三件事写进技能：模拟卷照用户学校考卷的格式排；资料做给谁就在封面和页脚印谁的名字；每份成品里的公式、符号和变量都用真正的数学排版。

- **照学校考卷的格式**：`assets/latex/mock-exam.tex` 新增 `\coverstyle{school}`（默认仍是 `simple`，默认输出与改动前逐像素相同）。school 封面独占第 1 页、全卷黑白，元素逐个对应宏：左上考生标签框（User ID / Name / Seat，`\labelboxfalse` 去掉）；右上 `\institution`、`\examkind`、`\examterm`、`\coursecode`；`\exammode` 加粗一行和 `\allowedaids` 说明句；`\examdate`、`\examtime`（印作 Duration，非官方时加 “(practice design)”）、`\examid`、`\examsections`、`\instructors`，空的行不印，`\examid` 默认空、原卷有这一栏时写 `\examid{\blankfield}` 留空线；横线下的 `\covertitle`（默认 “COURSE (Term): Title: Kind Exam”）与 `\practicenote` 练习标记；Last Name / First Name 栏；`\pointstable` 由每个 `\question` 的分值经 `.aux` 自动生成 Question / Points / Score 表和 Total（`\pointsperrow` 换行，`\pointstablefalse` 不印）；`\instructions` 列表；`\schoolhead`、`\schoolfoot`（默认页脚左两行 “COURSE Term Kind” / “姓名 (id) · 练习标记”，右 “Page x of N”）。本 skill 的二维码仍只在 `\makecover` 里调用一次；school 封面用竖排版本 `\skillqrstack`（2.4 cm 码、下面两行小字），放在右上角学校信息块右边，即原卷官方二维码的位置；封面溢出到第 2 页时日志报 “fuxi-pdf warning: the school cover runs onto page 2”（见下文复审修正）。`references/mock-exam.md` 新增“照学校考卷的格式”一节：先把原卷格式元素列成清单写进蓝图、逐项对应到宏、编译后与原卷并排比对、交付时列出照搬与没照搬的项；限度：不放校徽（用户给了图片才放）、不抄真实考试编号、座位号、条形码、官方二维码、考生照片或其他学生的信息，保留可见的练习标记，自编卷把学校版权行换成 “Practice exam prepared with fuxi-pdf”，只有题目就是用户交来的样卷原题时才保留原卷版权行。`scripts/check_mock_exam.py` 不再把封面设置里的数字（课程代码、日期、考试编号、说明、姓名、页眉页脚）当成题目数字。
- **示例**：新增 `examples/formula-sheet/mock-exam-school.tex/pdf`，与 `mock-exam.tex` 同样 6 题、32 分，`%% ── Q1` 起的正文逐字相同，只换封面和页眉页脚，按一份典型加拿大大学期末卷排；学校、课程、讲师、考生全是虚构占位（Example University、MATH 1806、Alex Chen / a2chen），考试编号和座位留空。
- **姓名**：五个 LaTeX 模板（`template.tex`、`sheet-solutions.tex`、`formula-sheet.tex`、`formula-sheet-bytype.tex`、`preamble.tex`）共用“fuxi-pdf 姓名 开始 … 结束”一段：`\candidatename[Last][First]{Full Name}`、`\candidateid{userid}`、`\candidatefoot`、`\withcandidate{..}`，以及封面标签 `\candidatelabel`（默认 `\candidatelabelzh` “姓名：”，英文成品换 `\candidatelabelen` “Prepared for:”）；`mock-exam.tex` 用同名同义的考生宏（`\candidatename`、`\candidateid`、`\candidatefoot`，没有 `\withcandidate`），不在这一段里。默认都空，空时什么都不印（考卷封面留空线）。学习册、详解印在封面或标题下和左页脚；题目卷印在封面姓名栏和每页页脚；两张公式纸印在页顶 Name 线上（`\namefill`，空时与原来的空线逐像素相同）。Typst 模板加 `candidate-name`、`candidate-id`，Markdown 四个模板加一行 `Prepared for:` 注释。名字来源只按顺序取：用户明说的名字 > 用户交来的本人考卷或样卷上印的姓名与 user id > 留空；不从账号邮箱、git 配置、文件路径或以前的会话猜，真实姓名不进公开仓库。`SKILL.md` 新增“姓名：做给谁就印谁”一节，交付时说明印了谁、来源是哪一条。
- **公式一律真数学排版**：`SKILL.md` 新增“公式一律真数学排版”一节，覆盖学习册、精讲、详解、模拟卷、summary、notes 以及 CS 和数学公式纸，给出错写→正写的例子，代码仍用等宽、不当数学；`compact-cheatsheet.md`（含 CS 的错写→正写表）、`walkthrough-style.md`、`slide-lecture.md`（MTBF 板书改成 `align*`）、`study-and-exam-pack.md`、`formula-sheet-solutions.md`、`bilingual-writing.md`、`quality-gates.md`（新增“正文数学”“姓名”两行）同步。新增 `scripts/check_inline_math.py`：只读正文、跳过注释、数学环境和代码，报出文本模式里的 `<=`、`!=`、`=` 连接的算式、`x^2`、`a_i`、`sum\_i`、`log2`、`sqrt(`、`O(…)`、`P(A|B)`、“2x2” 和 Unicode 数学符号（≤ ≥ ≠ ≈ × ∑ √ ∈ 希腊字母等）；文件可用 `% check_inline_math: math-env=board` 声明自己的数学环境。查不出用文字写的单字母变量、宏展开出的符号和图片里的文字，仍要看渲染图。
- **示例改动**：`check_inline_math.py` 在示例里找出并修正 `compact-math/cheatsheet.tex` 8 处、两张公式纸各 1 处（另把 “2x2 inverse” 标题改成 $2\times2$，`solutions.tex` 的位置标签同步）、`exam-content.json` 约 25 处（表格与板书注释里的 ≈ ×、英文问答里的 “A = MTTF / …” 等）；生成器 `latex_walkthrough.py` 让正文的 `$…$` 原样通过，`latex_exam.py` 把板书单元写成 `$\displaystyle …$`。当时 `tests/test_demo.py` 逐字比对的 6.033 正文字段（如 “N disks”“N+1”）没改，复审后已改（见下文）。

检查结果：14 个提交的 `.tex`（`assets/latex/*.tex` 与 `examples/*/*.tex`）`check_inline_math.py` 全部 PASS。重编的 PDF 都渲染看过：`cheatsheet.pdf` 仍 1 页、分栏不变，两张预览图重生成、`compact-math/validation.md` 哈希更新；四张公式纸各 1 页，只变一行，32/32 个标题仍在原栏；`solutions.pdf` 7 页，只变一个位置标签；`exam-reference.pdf` 18 页；`slide-walkthrough.pdf` 15 页，与改动前逐像素相同；`preview-sheets.png` 按原构图重生成。`mock-exam-school.pdf` XeLaTeX 两遍，0 错误、无 overfull/underfull，6 页 Letter：第 1 页是封面（标签框、右上信息块、Open Book 行与说明、Date and Time / Duration (practice design) / Exam ID（空线）/ Sections / Instructors、横线、标题行 “MATH 1806 (Fall 2026): Linear Algebra: Final Exam”、练习标记、Last / First Name、分值表 6 6 7 5 5 3 合计 32、五条说明），Q1–Q6 在第 2–6 页；每页页脚为 “MATH 1806 Fall 2026 Final” / “Alex Chen (a2chen) · Practice exam prepared with fuxi-pdf — not an official exam” 和 “Page k of 6”；封面右上角的二维码在 100、150、200、300、600 dpi 下都解码为 https://github.com/stevensun1005/fuxi-pdf，其他页没有。模板还在临时目录里带与不带 “Alex Chen / a2chen”、`\skillqrfalse`、各部件全关、分值表每行 4 / 10 / 13 题与无分值题各编译过。Typst 本机未安装，`template.typ` 的姓名改动没有编译。测试：`tests/test_mock_exam.py` 加 7 项（school 一对通过检查、正文与简单版相同、无 ©、PDF 封面与页脚内容、二维码只在第 1 页、宏默认值、封面设置里的数字不算题目数字），新增 `tests/test_inline_math.py`，`tests/test_cover_qr.py` 把 school 版的源文件和 PDF 加进带码清单。`python tools/check_package.py` PASS；`python -m unittest discover -s tests` 110 项通过；`validate.yml` 里的每条命令（覆盖台账两份、知识点认领、公式纸对照两对、`check_mock_exam.py` 三对含新增的 school 一对、新增的 `check_inline_math.py`）全部 PASS。中英文 README 各加一段说明（照学校格式、印谁的名字、公式用数学排版）、学校格式题目卷链接、选项表一句、一条可复制请求和 CI 说明；`examples/README.md`、`examples/formula-sheet/README.md` 同步。

### 复审后的修正（同日）

三路复审（学校格式、正文数学、规则文档）的问题逐条核实后修正：

- **封面溢出检测**：原来按 `\pagetotal` 估算，会误报（说明 6 条时二维码仍在第 1 页却报警）也会漏报（11 条以上、或 23 题三行分值表时封面已溢出却不报）。改为在封面最后一行放一个出页时才展开的 `\write`：封面末尾不在第 1 页就在 log 写 “fuxi-pdf warning: the school cover runs onto page N”。临时目录里用 3–8 条长说明各编 3 遍：3 条时二维码在第 1 页、Q1 在第 2 页、无警告；4–8 条时二维码在第 2 页、Q1 在第 3 页，每次都有警告；23 题与每行 14 题（13 题）两份也都报警。`mock-exam.md` 第 3 步改为看渲染图确认第 1 页装下整个封面、Q1 从第 2 页起，log 只作辅助。
- **编译遍数**：分值表第二遍才出现，撑长封面时页数会变。`mock-exam.md` 与模板注释改为编到 log 里没有 “Rerun” / “Label(s) may have changed” 为止（通常 3 遍，或 `latexmk -xelatex`），并核对最后一页 “Page N of N” 的 N 等于 PDF 页数。
- **长姓名**：新增 `\fitwidth{宽度}{内容}`（太宽就整体缩小）。`\fieldline` 的值只占本行剩下的宽度，页脚第二行限在 `\headwidth-7em` 内；“Maximiliana Alexandra Featherstonehaugh-Worthington / mfeatherstonehaughw” 在标签框、姓名栏里不再压框，页脚仍是两行，0 个 overfull。
- **分值表**：`\pointsperrow` 超过版心放得下的题数（默认边距 10）时自动减到放得下，并在 log 写 “fuxi-pdf warning: \pointsperrow{14} is wider than the page; the table uses 10 per row”（13 题、每行 14 题实测 0 个 overfull）；表头文字改为 `\pointstablelabels{Question}{Points}{Score}{Total}`，第一项默认跟 `\questionword`（改成 Problem / Marks / Earned / Sum 编译看过）。
- **`check_mock_exam.py`**：`calls()` 跳过任意个 `[..]` 可选参数，所以题目中间的 `\candidatename[Chen2][Alex]{Alex Chen 3}` 不再把 2、3 算成题目数字；`\pointstablelabels` 也算封面设置。加了回归测试。
- **示例占位**：模板注释里的 `STAT 1000`（真实存在的课号）改成 `STAT 0000`。
- **`check_inline_math.py`**：注释剥离现在知道 `\verb|..|`、`\lstinline`、`\mintinline`、`\url{..}`、`\href` 的网址和 verbatim 类环境里的 `%` 是字面字符（以前一个 `\verb|50%|` 就会让后面整份文件不被检查）；花括号、`\allowbreak`、`\-` 等不印字的东西匹配前先去掉，所以生成器写的 `sum\_\allowbreak{}i`、`a\_i`、`x\_\{ij\}`、`D\_1` 都能报出（单字母加一两个字符的转义下标算 script，`max\_len`、`p\_value`、`write\_back` 这类标识符不算）；新增 `\texttimes`、`\textpm`、`\textless`、`\textsuperscript{2}` 等文本符号命令，`E[X]`、`Var(X)`、`Pr[A]`，`n log n`、`lg n`、`O (n)`、`o(n)`，`p < .05`、`a<b`，以及 U+2212 减号、≪ ≫ ∘ ∖ ⊥ ∥ ℓ ½ ¼ ∴ ∵ ∠ 和全角 ＝ ＜ ＞；`>{$}c<{$}` 这样的数学列按数学读、其余列仍按正文查；未知命令的 key=value 可选参数和 `\newgeometry`、`\adjustbox`、`\tcbox` 等的选项不再误报；声明为数学环境的盒子（`math-env=board`）的 `[标题]` 按正文检查。`tests/test_inline_math.py` 加了这些用例（共 16 项）。
- **6.033 示例里剩下的纯文本变量**：`tests/test_demo.py` 改为对标题、要点、英文核心句、问答和板书标题都用 `expected_strings()`（正文逐字、`$...$` 按记号），书签和覆盖台账里的标题去掉 `$`。随后把 `demo-content.json`、`exam-content.json` 里的 $N$、$2N$、$N+1$、$A$、$p$、$i$、$j$、$k$、$R$、$P$、$D$ 和 RAID 5 布局表里的块名（$P_1$、$D_{1.1}$ …）都写成行内数学，复审指出的改写成文字的公式恢复为数学：$A=\mathrm{MTTF}/(\mathrm{MTTF}+\mathrm{MTTR})$、$30\times24\times60=43{,}200$、$1{,}000\times3{,}000/4=750{,}000$、$700{,}000/10{,}000=70$、$x\oplus x=0$、$P_{\text{new}}=P_{\text{old}}\oplus D_{\text{old}}\oplus D_{\text{new}}$、$p^2$、$N=4$。
- **粗体标题里的数学**：两张公式纸和题型版的 `\hd`、`\blk`、`\sd`（含模板）、cheatsheet 的 `\topic` 加 `\boldmath`，“$2\times2$” 等与粗体标题同重；cheatsheet 的 Termes Math 没有粗体，另设 `version=bold,FakeBold=2`，并让 `\topic` 用自己的盒子寄存器（`\boldmath` 会占用 0、2 号临时盒子，第一次试编时标题整行消失）。逐页精讲（Latin Modern Math）设 `version=bold,FakeBold=4`，标题、小节标题、板书标题和“记住”框都用粗体数学。考场册的数学用 range 把字母数字换成 Heros，unicode-math 在设了 range 时不能切换数学版本（试过后正文数学整段变粗或变成衬线体），所以考场册标题里的数学保持常规粗细，生成器里写了原因。
- **统计记号**：公式纸模板和详解模板里的斜体 `$Var$`、`$Cov$`、`$E(..)$`、`$bias$`、`$MSE$`、`$s.e.$`、`\h{sd}` 改成直立算子 `\Var`、`\Cov`、`\E`、`\bias`、`\MSE`、`\se`、`\h{\SD}`（三个模板各自定义；`formula-sheet-solutions.md` 与 `tests/test_sheet_formulas.py` 的引用同步）。
- **文档**：`compact-cheatsheet.md` 的块标题例子改成 `$\mathbb{E}$`、`$\operatorname{Var}$`，`$Var$ 与 $Cov$` 改成 `\operatorname`；`slide-lecture.md` 的短注例子改成 “代入 $N=4$”“两边同除 $N$”；`mock-exam.md` 开始前要问的第 8 项和 `SKILL.md` 的模拟卷一句加上“有没有本校考卷要照格式、印谁的名字（不给就留空，不猜）”，与 README 选项表一致；`SKILL.md` 说明封面名字标签按成品语言切换（Typst 的 `candidate-prefix`）。

修正后的结果：重编的 PDF 都与修正前逐像素比较，只看变化的区域（80–95 dpi）：`slide-walkthrough.pdf` 15 页、页高不变，第 1、7、11–14 页变化（行内数学与粗体标题数学）；`exam-reference.pdf` 18 页、各章起始页不变，第 1、3–5、7–12、14 页变化，RAID 5 布局表的校验块仍按 `^\$P` 着灰；`build_demo.py` 的复核日期改为 2026-12-16，覆盖台账与两张预览图随之重生成。公式纸四个 PDF 各 1 页，只在含数学的标题处变化，32/32 个标题仍在原栏，`preview-sheets.png` 按原构图重生成（用旧 PDF 重建与旧图逐像素相同）；`cheatsheet.pdf` 1 页，只有标题 04 一行变化，`compact-math/validation.md` 的哈希已更新。`mock-exam-school.pdf` 编 3 遍后 log 无 Rerun，与修正前逐像素相同。模板在临时目录编译：两张公式纸（pdflatex）、`sheet-solutions.tex`、`template.tex`、`mock-exam.tex`（XeLaTeX）0 错误、0 overfull。Typst 仍未安装，`template.typ` 的改动没有编译。`python tools/check_package.py` PASS；`python -m unittest discover -s tests` 115 项通过；`validate.yml` 每条命令都通过（覆盖台账 15 / 85 行，116/116 个知识点，公式纸 6 步与 19 步、32/32 个标题，三对模拟卷各 6 题 32 分 / 6 题 32 分 / 3 题 10 分，`check_inline_math.py` 14 个文件全部 PASS）。

### 二维码位置、行内公式底色与 README（同日）

- **学校格式封面的二维码占原卷二维码的位置**：原卷右上角通常有官方二维码。school 封面不再把本 skill 的码放在右下角，而是用竖排的 `\skillqrstack`（2.4 cm 码，下面 6 pt 的 “Made with fuxi-pdf · scan to get the skill” 和可点击网址，网址断成两行）放在右上角学校信息块右边，信息块相应变窄。`\makecover` 里仍只有一个 `\skillqr` 调用（school 时换成 `\skillqrstack`），`\skillqrfalse` 时右上角只剩文字。`mock-exam-school.pdf` 重编 3 遍：仍 6 页，0 overfull、无 fuxi-pdf 警告；第 1 页在 100、150、200、300、600 dpi 下 `cv2.QRCodeDetector` 都读出恰好 `https://github.com/stevensun1005/fuxi-pdf`，提取的网址文字与链接只在第 1 页。`mock-exam.md`、`SKILL.md`、`quality-gates.md`、两份 README 和示例说明改成同一说法：只借位置，不抄官方码的内容。
- **结束语不单独占一页**：`--- End of paper ---` 原来在 `\color` 之前没有 `\leavevmode`，颜色指令落在竖直列表里，前面多出一个可断页点，所以模板的 school 示例（取消注释那 12 行）出了只有结束语的第 3 页。改成 `\nopagebreak` + `\leavevmode\color`，并把模板第 3 题的作答线从 4 行减到 3 行：simple 与 school 两种封面都是 2 页。简单版示例 `mock-exam.pdf` 仍 5 页，只有第 5 页结束语上移 4 pt。
- **行内公式的底色与所在框一致**：公式纸普通版的 `\HL` 原来是 `\colorbox{white}`，公式在浅蓝标题条或色块里会露出一块白底。改成同尺寸、不涂色的 `{\setlength{\fboxrule}{0pt}\fbox{..}}`（题型版另设 `\fboxsep=0.5pt`），两份模板和两份示例同改。四张公式纸重编：高亮版与改前逐像素相同；普通版只在原来露白的地方变化；普通版与高亮版每个字符的位置差不超过 0.03 pt（两种盒子的取整不同），`tests/test_formula_sheet_demo.py` 改为按 0.05 pt 容差比较，而不是四舍五入到 0.1 pt 后比较。新增测试：公式纸普通版的 `\HL` 不涂底色，所有 `.tex` 不出现 `\colorbox{white}`。规则写进 `SKILL.md`“公式一律真数学排版”、`compact-cheatsheet.md` 与 `quality-gates.md`。
- **README**：中英文“安装”改成一段可直接粘贴给 Claude Code 或 Codex 的提示词（两边同一段）：助手自己判断 skills 目录（`~/.claude/skills` 或 `$CODEX_HOME/skills` / `~/.codex/skills`），没有就 clone、有就 `git pull`、有本地改动先停下，装 `requirements-dev.txt`，检查 XeLaTeX / Typst 和中文字体（缺的先问再装），跑 `tools/check_package.py`。删掉手动 clone 命令和单独的环境清单。“使用”改成 8 段可复制的请求（逐页精讲、一页公式纸、考场公式纸、详细参考册、模拟卷与详解、照学校格式出 sample final、样卷详解、从零学），用“用 fuxi-pdf skill”开头，两个助手通用，不再写 Codex 专用的 `$fuxi-pdf`；“参与开发”的命令也换成一段提示词。
- **复审剩下的小问题**：`compact-cheatsheet.md` 的例子改成直立的 $\operatorname{bias}$ 与 $\mathbb{E}$，页顶 `Name / ID#` 一条指向 `\candidatename` / `\candidateid` 和取名规则；`examples/formula-sheet/README.md` 的 school 版编译命令改成 3 遍。

检查结果：`python tools/check_package.py` PASS；`python -m unittest discover -s tests` 116 项通过；`validate.yml` 每条命令都通过。

## 2026-12-08：复习资料封面加本 skill 的二维码

仓库作者决定：不带进考场的成品封面或第一页默认印一个指向 `https://github.com/stevensun1005/fuxi-pdf` 的小二维码，看到资料的人扫码就能拿到这个 skill；用户说不要就去掉。

- **哪些放**：逐页精讲（学习册）、完整复习包各册、summary、notes、练习卷与答案、模拟卷题目卷与详解、样卷详解，以及 Typst / Markdown 版。**哪些不放**：一页或两页的公式纸（按主题或题型、普通或高亮）、紧凑单页 cheatsheet、详细考场册，以及用户说会带进考场的资料。只放封面或第一页一次。
- **LaTeX**：`template.tex`、`sheet-solutions.tex`、`mock-exam.tex` 导言区加同一段代码（“fuxi-pdf 二维码 开始 … 结束”）：`qrcode` 宏包画矢量码（纠错 M，2 cm，纯黑），右侧灰色两行小字：标签 `\skillqrlabel`（默认中文 `\skillqrzh`“用 fuxi-pdf 制作 · 扫码获取这个 skill”，英文 `\skillqren`“Made with fuxi-pdf · scan to get the skill”，双语可两行都印）和可点击的网址 `github.com/stevensun1005/fuxi-pdf`（固定用 Latin Modern Mono，`\fontfamily{lmtt}`，因为 Consolas 等等宽字体的连字符提取出来是 U+2010，复制的网址会错）；开关 `\ifskillqr`，`\skillqrfalse` 去掉。位置：学习册封面最后一行之下居中；详解标题和说明之下居中；题目卷封面姓名栏右边（姓名、学号改成左边两行，二维码在右，不另占一行；题目卷模板是英文，“本卷设置”里换成英文标签）。逐页精讲没有封面，放在第 1 张成品页讲解末尾、“记住”框之后右对齐。公式纸两个模板不改。
- **Typst**：新增 `assets/typst/fuxi-pdf-qr.svg`，与 `template.typ`、`preamble.typ` 同目录（Python `qrcode` 生成，纠错 M、版本 3、29×29 模块、无留白边，输出固定，重新生成用 `python tools/make_qr.py`）；`assets/typst/template.typ` 封面后加 `#let skill-qr = true` 开关和同样的二维码 + 标签 + 网址块。顺带修正模板原有的 `#cover(subject: ...)`：`preamble.typ` 里 `subject` 是位置参数，按名字传 Typst 会报错，改为 `#cover("<科目/项目名称>", ...)`。本机没有 Typst，Typst 模板和这段二维码都没有实际编译、没有解码验证，只核对了代码和 SVG。
- **Markdown**：四个模板开头（标题信息之后、第一条分隔线之前）加一行“用 fuxi-pdf 制作 · 获取这个 skill：<网址>”，上方注释写明不要时删掉；Markdown 没有二维码，`quality-gates.md` 对它只查这一行和网址。
- **规则**：`SKILL.md` 新增“封面二维码”一节（默认放、哪些放哪些不放、怎么放、怎么去掉，交付时提一句可以去掉），交付段落同步；`study-and-exam-pack.md`（学习册放、考场册不放）、`walkthrough-style.md`、`compact-cheatsheet.md`（不放）、`mock-exam.md`（题目卷与详解放，`\skillqrfalse`）、`output-schemas.md`、`note-modes.md` 与 `quality-gates.md`（新增“封面二维码”一行：该有的有、不该有的没有、能解码）同步；中英文 README 各加一句说明和一条常见问题。
- 顺带修正 `template.tex` 作业答案一行原有的编译错误（`\quad$\Big($说明\Big)$` 让后面的 `\end{enumerate}` 落进数学模式），改为 `\quad（说明）`。

检查结果：三个 LaTeX 模板用 XeLaTeX 各编译两遍，0 错误、无 overfull（`template.tex` 原有一处 `~\\[0.3em]` 的 underfull 与本次无关）；页数不变（3、3、2 页）。第一页分别在 300 dpi 与 150 dpi（约等于 2 cm 实际打印尺寸）渲染，OpenCV `QRCodeDetector.detectAndDecode` 都读出恰好 `https://github.com/stevensun1005/fuxi-pdf`，量得码边长 19.8–20.1 mm；其余页没有二维码。英文标签和中英双语标签的变体也编译并解码通过。加 `\skillqrfalse` 后三个模板逐页渲染与改动前（`template.tex` 只修了上面那行）逐像素相同，提取文字里没有标签和网址。SVG 按路径栅格化后在 150 dpi 与 300 dpi 等效尺寸下解码正确，重复生成字节相同。看过三个模板第一页的渲染：二维码和小字不压标题、不挤信息框。pdfium 渲染时码内模块间有极细的白缝（`qrcode` 宏包逐模块画方块所致），poppler 渲染没有，不影响解码。

示例：逐页精讲的生成器 `examples/latex_walkthrough.py` 从 `template.tex` 原样取用同一段代码，在第 1 页“记住”框之后右对齐放 `\skillqr`；精讲的等宽字体是 Consolas，网址那一行靠代码段里固定的 Latin Modern Mono 才能复制出正确的连字符。重新运行 `build_demo.py`：精讲第 1 页高度从 1360.63 pt 增加一档到 1417.32 pt，其余 14 页逐像素不变；考场册重编后文字与渲染逐页相同（只差生成时间，所以没有提交新文件），不带二维码；预览图、`inventory.json` 不变，`coverage.csv` 只更新第 1 页的复核说明。`examples/formula-sheet/` 的详解和题目卷导言区与模板同步，XeLaTeX 各编译两遍，0 错误、无 overfull/underfull：详解仍为 7 页（第 1–3 页的板书分页略有移动），题目卷用英文标签；题目卷第 1 页本来就排满，二维码即使放在姓名栏右边也多占约 14 mm（Question 1 下移 14.3 mm；原先单独一行时是 21.8 mm），会让题目卷变成 6 页、第 6 题题干和作答框拆到两页，所以把 Q1 (a)(b) 的作答框各缩 0.6 cm（4 / 4.2 cm → 3.4 / 3.6 cm），仍为 5 页、分页与原来相同（第 2–5 页与加码前逐像素相同）。四张公式纸、紧凑 cheatsheet 和考场册都没有二维码。三份带码 PDF 的第 1 页在 300 dpi 和 150 dpi 下 `cv2.QRCodeDetector` 都读出恰好 `https://github.com/stevensun1005/fuxi-pdf`，边长 19.8–20.1 mm；其他页没有读出这个网址（精讲第 4 页原课件截图里的 Windows 蓝屏二维码读出的是它自己的 stopcode 网址）。看过三份第 1 页的渲染与放大图，二维码不压正文。新增 `tests/test_cover_qr.py`（13 项，不需要 TeX）：三个模板和三份示例源文件的代码段逐字相同、默认 `\skillqrtrue`、网址用固定等宽字体；每份源文件只调用一次 `\skillqr`，而且在封面上（学习册和详解在正文第一个 `center` 里、目录和换页之前，题目卷在 `\makecover` 里，精讲在第一个 `walkpage` 里）；公式纸模板、示例公式纸、cheatsheet 与考场册源文件没有；模板、Typst、Markdown 里的网址都是这一个，Markdown 那一行在第一条分隔线之前，Typst 的 SVG 在模板同目录、`#cover` 的调用与 `preamble.typ` 的参数一致；SVG 的模块与 `qrcode` 按网址生成的矩阵相同，并与 `tools/make_qr.py` 输出逐字相同（`qrcode` 已加进 `requirements-dev.txt`，CI 也跑这项）；三份 PDF 只在第 1 页有网址文字、标签和链接，提取出的网址逐字正确，其余 7 份 PDF 没有网址文字（U+2010 连字符也算）和链接；装了 OpenCV 时再解码三份 PDF 的每一页与 7 份无码 PDF 的每一页（150 dpi，第 1 页另加 300 dpi）和 SVG（CI 没有 OpenCV，这 3 项跳过）。在复制的目录里隐藏 OpenCV 做过反证：SVG 换成编码错网址的码、模板把 `\skillqr` 挪到文末、Typst 按名字传 `subject`、Markdown 那一行挪到文末，各自都让测试失败。`python tools/check_package.py` PASS；`python -m unittest discover -s tests` 91 项通过；CI 里的 `validate_coverage.py` 两份、`validate_slide_points.py`、`check_sheet_formulas.py` 两对、`check_mock_exam.py` 两对全部 PASS。

交付前的审查（版式、规则、测试三方面）确认并修正：题目卷二维码原先单独占一行（约 22 mm），改到姓名栏右边；精讲的 Consolas 让网址复制出错，改在共用代码段里固定网址字体，示例生成器不再需要单独处理；Markdown 那一行原在文末，与“只放封面或第一页”不符，移到开头；“极简 cheatsheet”按 `summary` 做时规则互相矛盾，现写明用户叫它 cheatsheet、速查纸或公式纸的不放；Typst 模板要的 SVG 原在 `assets/qr/`，模板原地编译会找不到，现放在模板同目录；中文 README 的“考场册”改回全文一致的“详细参考册”；`mock-exam.md` 加了加码或去码后重查分页的提醒，`walkthrough-style.md` 写明长页整页缩印到 A4 会扫不出、打印要在标准纸版第 1 页放码；测试补上上面列出的几项。没有改的一项：pdfium 系阅读器（Chrome、Edge 内置）里码的模块之间有极细白缝，因为 `qrcode` 宏包逐模块画方块；poppler 渲染没有，解码不受影响，改成图片文件会失去“只靠宏包、不另带文件”的做法，所以保留。

## 2026-12-08：模拟卷题目卷模板、样卷详解与题目/详解一致性检查

用户要求把“怎么出模拟卷（sample test）”写进技能，并问样卷和详解的格式里有没有。原来只有 15 行的 `references/mock-exam.md` 和详解模板，缺题目卷模板、示例题目卷、题目卷与详解的一致性检查，也没写用户交来样卷时怎么写详解。

- `references/mock-exam.md` 重写为完整做法：开始前一次问齐题量、时长、总分、题型、范围、语言、能否带公式纸、要不要题目卷、几套；流程 A 出模拟卷（蓝图 → 题目卷 → 独立详解，详解每题“题目原文框 → 考点 → 解题模板 → 板书 → 答案框 → 易错 → 评分建议（非官方）”，有公式纸时每步对照公式纸，没有时板书写普通对齐步骤）；流程 B 给用户的样卷/往年卷写详解（保留原题号、分值、措辞，逐字抄题，原题号和出处页写在 `\qhead` 标题里而不是题目原文框里，不编分值，重打题目卷时官方时长、分值加 `\officialtrue`，详解开头改为“<样卷名> 详解，不是官方答案”，有官方答案时按其方法并标出差异，超纲或题意不清的题标出，样卷只留在用户输出目录）；核验与命名（Set A/Set B 不覆盖，样卷详解 `sample-test-solutions.pdf`）。开头写明与 `practice` 的分界：限时、有分值的整卷或一份现成卷子的详解走 `mock-exam`，按主题、不限时的练习走 `practice`。
- 新增题目卷模板 `assets/latex/mock-exam.tex`（XeLaTeX、Letter）：`\coursename`、`\setname`、`\examtime`、`\totalmarks`、`\question{N}{M}{标题}`、`\subq{a}{M}`、`\answerspace`、`\answerlines`、`choices`/`\choice`，以及 `\allowedaids`、`\providedvalues`、`\makecover`、`\officialtrue`、`\namelinefalse`、`\papersection`、`\questionword`；封面注明非官方时长与总分是练习设计；不写 `\examtime`/`\totalmarks` 时封面不印该行，`\question{N}{}{..}` 不印分值括号，供没有分值的样卷使用。模板 3 题（含选择题和分小问的题）与 `assets/latex/sheet-solutions.tex` 的 3 题详解成对。
- 新增 `scripts/check_mock_exam.py`：核对题目卷与详解的题号连续且题数相同、每题分值相同、小问分值之和、总分、详解小问字母在题目卷中存在、题目卷不含答案材料，以及每题题目里的数字与详解题目原文框一致；用了 `\qpart` 时字母须与 `\subq` 一一对应；整卷没有分值时跳过分值三项并在 PASS 行写 “no marks given”；`\qhead` 也认 “Problem N”；不判断答案对错和方法好坏。CI 对示例和模板两对各运行一次。
- 示例 `examples/formula-sheet/mock-exam.tex/pdf`：与已有详解同样的 6 题、32 分，时长为练习设计，可带一张公式纸。
- `assets/latex/sheet-solutions.tex`：开头注释补上没有公式纸时的写法、`check_mock_exam.py` 命令和样卷详解的题头/出处写法；新增 Q2（选择题）和 Q3（`\qpart` 分两问）两题详解，位置总览表同步加两行，`check_sheet_formulas.py` 对模板的步数由 2 变为 6（`tests/test_sheet_formulas.py` 同步）。
- 新增 `tests/test_mock_exam.py`（19 项，不需要 TeX）：最小一对通过；分值、总分、题号、小问分值、多出或漏掉的 `\qpart`、答案泄露（含小写、`\textbf{Answer}:`、`Ans:`、`解：`、`答：`）、改动的数字、缺题目原文框都会报错；正文里的 “1 in 6”“30 cm” 算数字，版面长度、`\papersection`、`\\%` 后的注释和填空横线不算；没有分值的样卷（`Problem 1`、题头带出处）通过；示例与模板两对都通过；示例 PDF 为 5 页 Letter 且无答案。
- `SKILL.md`（描述、模式表 `mock-exam`、模拟卷段落）、`output-schemas.md`、`quality-gates.md`（新增“模拟卷/样卷”行）、`formula-sheet-solutions.md`、中英文 README（成品说明、示例链接、选项表、两条可复制请求、CI 说明）与两个示例 README 同步更新。

交付前由三名审查者（使用者、检查脚本、文档一致性）分别审查，确认的问题已全部修正：没有分值的样卷原来编译报错、检查脚本无法通过；出处标签放进题目原文框会被当成题目数字（“p.2” 还被读成 0.2）；官方时长被标成练习设计且文档没提 `\officialtrue`；“1 in 6”“30 cm” 这类正文数字被当成长度忽略；漏写的小问不报；`\\%` 后的注释没去掉；分部标题和 `multicols{2}` 的数字算进题目；常见的答案标记漏报而填空题误报，题目原文里的 “Find all real solutions:” 被当成答案标记，填空横线里写了答案却不报；示例题目卷的导言区落后于模板（已同步，5 页逐像素不变）；模板两份不成对；`practice` 与 `mock-exam` 分界不清；答案册内容要求三处说法不一。

检查结果：`python tools/check_package.py` PASS；`python -m unittest discover -s tests` 78 项全部通过；`validate_coverage.py` 两份 PASS（15 行、85 行）；`validate_slide_points.py` PASS（15 页 116/116 点）；`check_sheet_formulas.py` 模板一对 PASS（6 步），示例一对 PASS（19 步，32/32 个标题在 PDF 中定位）；`check_mock_exam.py` 示例一对 PASS（6 题、32 分），模板一对 PASS（3 题、10 分）。示例题目卷用 XeLaTeX 编译两遍为 5 页 Letter，0 错误，无 overfull/underfull，逐页看过没有答案；题目卷模板（2 页）、详解模板（3 页）和去掉分值与时长、加 `\papersection` 的样卷变体（2 页）也都编译为 0 错误、无 overfull/underfull，并查看了渲染图。

## 2026-12-08：三个示例改用 XeLaTeX 重做

先审计三个公开示例，再分别重做，每个都经内容与版面两轮独立审查、修正和最终复核。

- **逐页精讲**（15 页）：由 `examples/latex_walkthrough.py` 从 `demo-content.json` 生成 `slide-walkthrough.tex`，取代 ReportLab。23 块板书改为按等号对齐的真公式（原来是 Unicode 拼的伪公式）；中文禁则、代码框里的中文对齐、断字问题随之消失；压缩各页之间的重复讲解；原第 9 页的文字替身页重画。每页讲解对照 OCW 官方提纲核对，提纲没说的推断标“推断”或“课件外补充”。
- **详细参考册**（10 → 18 页）：由 `examples/latex_exam.py` 生成 `exam-reference.tex`。计算从代码框改为板书；C01 补强；补上小写入的校验更新；Q/A 不再跨页拆开；新增附录 A1–A5；英文索引逐条核对所指页确有该术语（去掉文中没有的 “bathtub curve”，修正一处错指）。
- **单页公式纸**：`cheatsheet.typ` 改写为 `cheatsheet.tex`（仍是 1 个 Letter 横向页、20 个主题、4 处中文提示），修正行距碰撞、`a^T(b-p)` 上标、分段函数、四栏不平衡和引用折行；`coverage.csv`、`sources.json` 按实际印刷的引用重新生成。详见 [示例核验记录](../examples/compact-math/validation.md)。
- `build_demo.py` 改为调用两个生成器的编排脚本；`tests/test_demo.py` 改从 `build-report.json` 读页数，按 NFKC 比对板书文字，检查 LaTeX 源码不漏进 PDF，并沿 `DescendantFonts` 检查字体嵌入。`references/slide-lecture.md` 的板书格式说明同步改为 LaTeX 对齐行。

已知小瑕疵：逐页精讲中“）”后紧跟“，”时，两端对齐会让间距在约 6–9 pt 之间变化（改为不可伸缩会挤压其他标点，生成器的版面检查会拒绝）；参考册第 6、7、12 页底部约两成留白。`tools/check_package.py`、全部单元测试、两份覆盖台账、知识点认领与两份公式纸核对均通过。未做实体打印。

## 2026-12-08：重写 README，删除无用文件

中英文 README 重写为“三种成品 → 示例 → 安装 → 使用 → 质量 → 常见问题 → 开发 → 许可”，删去重复的语言说明、内部流程细节和模式标识表（模式见 SKILL.md）；补上 Claude Code 安装方式；开发一节按 CI 实际检查改写；许可表写明 18.06SC 考场公式纸示例。`examples/README.md` 把 10 页详细参考册误称 cheatsheet 处改正。删除被 `assets/latex/template.tex` 取代的 25 行示例稿 `assets/review-template.tex`（下文 2026-10-21 记录中提到的这个文件已不在仓库）。`examples/compact-math/preview.png` 虽与 `preview-english.png` 逐字节相同，但为兼容外部旧链接保留；git 只存一份，不占额外空间。`tools/check_package.py` 与全部单元测试通过。

## 2026-12-07：新增考场公式纸示例（按主题版 + 题型版 + 对照详解）

用公开的 MIT OCW 18.06SC 线性代数材料（与 compact-math 同一批来源）按新格式做了一套完整示例 `examples/formula-sheet/`：按主题版、题型版两张一面公式纸，各有普通版与高亮版，配 6 题自编模拟卷详解（19 步，每步同时标两张纸上的位置）。CI 增加对这份详解的 `--also-sheet` 核对；新增测试检查页数与纸张、核对通过，以及高亮版与普通版每个字符位置相同。

做示例时发现并修正了两处模板问题：

- `assets/latex/sheet-solutions.tex`：上一版改用 `\NewDocumentCommand{\fstep}{m m g}` 后参数不能含 `\par`，与参考文件“纸上分两行的公式用 `\par` 照抄”冲突；改为 `+m +m +g`，带 `\par` 的一步实际编译通过。
- `assets/latex/formula-sheet.tex`、`formula-sheet-bytype.tex`：高亮盒子不能断行而普通版能，两版可能在不同位置换行，与“两版版面完全相同、位置标签对两版都成立”不符。普通版的 `\HL{}` 改为同样大小的白底盒子；两个模板与示例的普通版、高亮版逐字比对，差异为 0。

示例经两轮独立审查和一轮最终复核（每条发现再由另一名复核者尝试推翻），确认的问题全部修正，包括公式缺适用条件（方阵、连通、主元列在前、$r=n$、可逆、$\det A\ne0$、消元不换行）、条件折行后与公式分在两行、一处网络方程符号矛盾、行号提示与印刷行不符、栏底空白。详见 [示例核验记录](../examples/formula-sheet/validation.md)。单元测试 54 项全部通过。未做实体打印。

## 2026-12-07：公式纸可选按主题或按题型，详解可同时标两张纸

按用户在实际复习中新定的做法更新：

- 公式纸排法可选：按主题版（原模板）或题型版（每种题型一个块，块里按解题顺序放齐所需公式）。新增模板 `assets/latex/formula-sheet-bytype.tex`：`\sd` 大段横条、`\blk{编号. 题型}` 块标题、`\rulesep` 横线隔开的无标题补充段。
- 求和后面跟斜杠分式时加括号；用普通括号而不是 `\big(`，避免段落被挤到下一栏。改动后对比各标题所在面和栏。
- 高亮按目标考试的重要性选（考试公告、核心公式、以前丢分处），不按模拟卷用到与否。
- 详解可同时标两张纸：`\fstep{原版位置}{原公式}{题型版位置}`，题型版位置可写“第 N 面 / 块编号”。

核对脚本：默认标题宏加上 `blk`、`sd`；`第 N 面` 等同 `Side N`；只有 `\blk` 块能按编号找、能不写栏（按主题版里碰巧以 “T2”“H0” 开头的标题仍按文字匹配、必须写栏）。两张纸时用 `--also-sheet`：第一个位置只对原版，第三个参数只对题型版，原公式要在两张纸上都逐字出现，每步都要写第二个位置（或写明“题型版没有”）；第三个参数和 LaTeX 一样可以写在下一行。`\text{}` 与 `\mid`/`|` 这类印出来相同的写法视为相同；同一个 `$...$` 里用逗号、分号或 `\quad` 连起来的几条公式分别核对。修正一处既有问题：pdflatex 把 fi、ff 印成连字，PDF 里带 “Stratified”“Difference” 的标题以前找不到位置（用户题型版 31 个标题中 4 个；按主题版 38 个中由 33 个变为 36 个找到，剩下 2 个以公式开头）。新位置检查下用户三份现行详解（141 步）对原版仍全部通过。

第一版写完后请三名审查者分别尝试打破新功能、对照用户在另一会话定下的规则检查文档与模板、抽查真实数据，再由独立复核者逐条复现。确认的问题已修正并补测试，其中最重要的是第一版让任何位置都能在两张纸上找标题：按主题版的位置可能被题型版的大段标题满足，使原版上缺的公式通过。另修正：编号匹配误用于按主题版标题、下一行的第三个参数被忽略、`X1下方`（编号后无空格）认不出、同一错误重复报出；题型版模板改为和用户实际公式纸一样在 `\blk`、`\sd` 里用较小的 `needspace`，补上 SURVEY SAMPLING 大段标题；文档把“排法”列为和页数、语言同一轮问的第三个问题。

在用户另一会话正在改写、尚未定稿的“两张纸都标”的三份详解上试运行：题型版位置都能对上实际的面和栏，只有“最后一栏横线下方”这种没有标题的写法对不上（共 3 处，脚本提示改成“X2 下方横线后”）；另报出 88 处原公式在题型版上不是逐字相同（25 + 32 + 31，题型版是改排的，有些行缺失或写法不同），审查者逐条核过，属于两张纸内容的真实差异，交给用户处理，未改用户文件。两个公式纸模板（普通版、高亮版）与带两个位置的详解（含第三个参数写在下一行）实际编译并查看渲染图。单元测试共 51 项，全部通过。未做实体打印。

## 2026-12-07：考场公式纸与公式纸对照详解

按用户在实际课程复习中定下的格式更新：

- 公式纸：可正反两面、每面排满；考试只允许写公式时，定义写成公式、证明写成不带文字的连等式、补上可代入的通用工具公式；同一源文件出普通版与高亮版。新增模板 `assets/latex/formula-sheet.tex`。
- 详解：每一步“原公式（与公式纸一字不差，标 Side / 第 k 栏 / 标题）→ 代入值 → 代入计算”，开头附位置总览表。新增 [formula-sheet-solutions.md](../references/formula-sheet-solutions.md)、模板 `assets/latex/sheet-solutions.tex` 与 `scripts/check_sheet_formulas.py`。

两个模板本机实际编译（pdflatex 普通版与高亮版各 1 页、XeLaTeX 详解 1 页）并查看渲染图。核对脚本在三份真实详解（共 141 步，学生自用，未入库）上运行：一份全部通过；另两份共报出 3 处。其中 2 处属实（查表值 $1-\alpha=0.95\Rightarrow c=1.960$ 写进了原公式框，已改到“代入值”）。第 3 处是**误报**：那条近似式其实印在公式纸上，只是纸上带 `\underbrace{...}_{\text{within}}` 标注，脚本当时没有忽略这种标注；发布时误记为“近似式不在纸上、没有误报”。随后修正：脚本把 `\underbrace`/`\overbrace` 的标注当作注释忽略，补了对应测试，详解也改为照抄带标注的原行；三份详解重跑全部通过。之后又把“查表值写进原公式框”变成脚本能直接点名的错误：原公式框里纸上没有的小数（含 `.975`）、“= 2”式赋值、全角数字、“⇒”或“查表”，无论写在 `$...$` 里还是外面，都会报错并提示移到 `\vals`；单独一个数字的 `$1.960$` 即使在纸上的查表里出现也报错（此前写在 `$` 外的“查表 c=1.960”和单独的 `$1.960$` 都会漏过）。把旧的两种错法放回 Set A 副本时都能报出，三份现行详解仍全部通过；模板与参考文件也补了对错示例和带标注、分两行的照抄写法。这一改动另请三名审查者对照真实公式纸尝试制造误报和漏报，再由独立复核者逐条复现：确认的 2 处误报（用 `;\quad` 等连接两段带“(7.4)”的纸上文字、`\vspace{0.5ex}` 等排版间距）和 3 类漏报均已修正并补测试。故意把位置改错一栏时能报错。单元测试共 9 项（含用 ReportLab 生成 PDF 检查页与栏），全部测试通过。未做实体打印。

## 2026-11-29：逐页册改为教授式逐点讲课，公式写板书

逐页精讲改为“先拆点、再逐点讲课、最后逐点核对”：新增 [slide-lecture.md](../references/slide-lecture.md) 与 `scripts/validate_slide_points.py`。旧演示每页固定 4 段、约 230–350 字，按新规则 15 页全部不通过（缺少知识点清单）。

全讲 15 页按新规则重写：共 116 个知识点（标题、每个 bullet、图中元素、强调符号、页脚等）全部讲到。第一版每页 2,500–6,800 字，用户反馈太长、数学部分应像板书，于是加上篇幅上下限（每个实质点正文 60–300 字，开场与收束不超过 200 字，跨页不重复）和“正文不写等式”的检查，并把公式、推导与计算全部改为板书块（一步一行、右侧短注）。现全讲正文约 15,400 字（每页约 400–1,600 字），另有 18 块板书。

每页由写作者以外的审查者对照原页图像逐元素复核（核对是否漏点、板书推导是否正确、是否仍啰嗦），每页最多 3 轮；第 10 页的阻断问题（单盘故障模型在第 8、10 页之间互相回指）已修正，其余次要意见已处理。逐点校验 116/116 通过，Python 3.13 上 36 项测试通过。重编后的 15 页精讲实际渲染并逐页查看，无溢出、重叠或截断；发现并修正了板书短注列中 `≪` 缺字的问题，并扫描全部演示文字确认所用字体不缺字。LaTeX 导言区新增的 `board` 环境用 XeLaTeX 实际编译并查看；Typst 版 `#board` 未在本机编译（未安装 Typst）。考场册内容未改，仅随源映射重编。未做实体打印。

## 2026-10-21：新增紧凑数学示例

新增 [线性代数单页示例](../examples/compact-math/README.md)。Typst 0.15.0 实际编译为一个 Letter 横向页面，保留四栏三色、20 个小节；最新版本为英文优先，仅 4 处难点补中文，已检查整页、四栏放大与灰度渲染。21 份官方摘要共 85 个源页的台账精确集合校验通过，省略内容与原稿笔误处理均有记录。Python 3.13 上现有与新增测试共 **26 项通过**。本轮未重新编译下方旧示例；新 PDF 的哈希与具体检查见 [数学示例核验记录](../examples/compact-math/validation.md)。未做实体打印。

单页示例随后按用户要求移除底部页脚，四周边距收至 3.5 mm，并增补公式、条件与算例。最新版本的字符量、公式复算、排版与哈希见同一份数学示例核验记录。

本次确认 GitHub 原英文预览与本地 SHA-256 相同，首页原本先展示独立的多页双语册。现将英文单页示例移至首页首个预览位置，使用独立的 `preview-english.png` 路径；旧 `preview.png` 保留以兼容历史链接。制作前的页数与语言分别确认，缺失时合并提问。

## 此前的全讲演示检查

检查日期：2026-10-21。以下是本次仓库的实际检查范围；修改后应重新检查。

- 技能结构与 UI 元数据校验通过，界面名为“复习pdf”；本地 Markdown 链接可解析。
- Python 3.13 上 22 项单元测试通过，涉及整页漏记、重复页、无效页数、未决项、排除理由、真实课件身份、原页映射、全文保留、字体、英文问答、数值复算、旋转页嵌入方向与 PDF 目录实际落点。
- 台账与全讲真实页数一致：`MIT6.033-L14` 共 15 页；14 页 covered，1 页 administrative（原第 15 页的出处/许可页，逐页保留并定位到考场附录）。
- 实际生成并渲染检查：15 页课件公开适配版、15 页 A4 宽度长页精讲、10 页标准 Letter cheatsheet。原第 9 页被明确替换为文字适配，未嵌入排除许可的厂商图；其余 14 页与上游对应页渲染一致。
- 两册的代码/伪代码框、对比表、提示框、中文和英文、代码缩进、字体回退、原页边缘与页脚均检查。Cheatsheet 含 7 个考点、14 道自编英文短答、稳定的印刷目录与英文索引、15 页原页定位表；题目与答案未因分页而丢失。
- 可用性例独立复算为 43200/43210=0.99976857；与提纲 .9997 的近似差异明确说明。XOR 恢复、容量记号与独立性前提也已核对。README 预览对应精讲第 12 页和 cheatsheet 第 3 页。
- `assets/review-template.tex` 使用 XeLaTeX 连续成功编译两遍，渲染检查中文、英文与公式；包含未安装首选字体时的回退。
- SVG 封面在浏览器渲染后检查。演示使用 MIT OCW 的公开课件，没有使用个人资料或用户的课程文件；课件和改编演示按 CC BY-NC-SA 4.0 标注，代码仍按 MIT 许可。

单元测试与覆盖脚本不证明任意课程内容正确。完整上游 LaTeX/Typst 模板未在本次发布中全部编译；使用时需按实际环境核验。GitHub Actions 的各次结果以仓库 Actions 页面为准，不由本记录代替。
