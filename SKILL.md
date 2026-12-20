---
name: fuxi-pdf
description: 复习pdf：将 PDF/PPTX 课件、教材或提取文本制作成带来源页码的复习 PDF。支持原页在上、教授式逐点讲课在下的逐页版（每页先拆出全部知识点再逐一讲解，不漏点），以及可选语言的紧凑公式纸（一页或正反两面，按主题或按题型排，可出普通版与高亮版）与不限页详细考场册；也支持完整复习包、七步笔记、练习卷与模拟卷（题目卷和独立详解，sample test / mock test / practice test），并可为用户交来的样卷或往年卷（past paper）写详解；详解可逐步对照公式纸（原公式→代入值→计算，标公式纸位置）。适用于课件精读、零基础复习、考点和易错辨析；纯 PDF 合并拆分、一般问答不使用。
---

# 复习pdf

将课程资料变成能学习、能查证、能打印的复习文件。一个入口处理逐页教学、考场资料、完整复习与练习卷，无需串联多个技能。第三方素材的许可见 [sources.md](references/sources.md)。

## 默认选择与模式

### 制作前确认页数、语言与公式纸排法

制作复习 PDF 或 cheatsheet 前，先检查当前用户是否已经明确各成品的语言偏好；若没有，**必须主动问：“想要英文为主（少量中文难点注释）、中文解释较多（保留英文术语和答题句），还是完整中英双语？”** 不从用户聊天语言、课件语言、考试答题语言、页数或仓库示例推断整份资料的语言比例，也不把某位用户的偏好强加给其他人。

已明确的语言要求或当前任务中已回答的偏好直接沿用，不重复问；两册可以分别选语言。页数和语言都缺失时，一次提出两个问题，避免分多轮打断；要做一页或两页的公式纸、排法（按主题 / 按题型）也没说时，把排法作为第三个问题放在同一轮里。等待答复时可读取来源和建立台账，但不自行决定语言；等待时间不构成回答。用户明确说“你决定/随便”时才可采用下文的代选建议，并说明所选语言。此规则不是额外的发布审批。

请求包含 cheatsheet、公式纸或考场速查纸时，先检查当前任务是否已有明确页数。若没有，**必须主动问：“这份 cheatsheet 要一页、两页，还是不限页数？”** “详细一点”“重点”“打印”“极简”或附了样式参考，都不等于明确页数；不能自行默认一页或不限页。已有明确答案则沿用，不重复问。等待回答时可读取资料与建立来源台账，但不自行确定最终篇幅；等待时间不构成回答。

一页指一个 PDF 页面/打印面；明确“一张纸双面”则是两页。有实质歧义时才澄清。页数确认仅针对 cheatsheet，不阻塞同时请求的学习册准备，也不把普通复习 PDF 一律变成限页速查。

**明确要一页时，默认使用 [紧凑型公式纸版式](references/compact-cheatsheet.md)**：横向标准纸、多栏、窄边距、黑蓝红语义配色、公式与短句密排。它优先于下面的单栏、宽松代码框、详细问答和目录索引默认值。明确两页（正反两面）的公式纸同样用这种版式，每面排满。考试规定“只能写公式”时，按 compact-cheatsheet.md 的“考场公式纸”写法：只写公式，定义写成公式，证明写成不带文字的连等式，补上可代入的通用工具公式；用户要自己标重点时，从同一源文件出普通版与高亮版，高亮的是对目标考试重要的公式，不是模拟卷用到的公式。一页或两页的公式纸还要选排法：**按主题版**（按章节排，公式不重复）或**题型版**（每种题型一个块，块里按解题顺序放齐所需公式）；用户没说时，和页数、语言放在同一轮里问，也可以两种都做。明确不限页才使用详细册的自然分页。用户指定的语言、纸张与版式始终优先，不据此推断考试允许多少纸张。

页数与语言确认后，根据用户请求选择模式，其余已有合理默认值无需打断任务：

| 请求 | 模式 | 默认交付 |
| --- | --- | --- |
| 复习 PDF 和 cheatsheet、按之前方式准备学习与考场两册 | `study-pack` | 按所选语言的逐页精讲 PDF + 可打印考场重点 PDF；可编辑源文件与覆盖报告 |
| 每页课件都解释、上面原课件下面讲解、像老师讲课一样讲每页 | `slide-walkthrough` | 每张原课件对应一张竖版讲解页：原页在上，教授式逐点讲课在下，页上每个知识点都讲到；按所选语言，附来源映射与逐点核对 |
| 打印带进考场、详细 cheatsheet、考场重点复习资料 | `exam-reference` | 先确认页数与语言；按选择制作英文、中文偏多或完整双语的打印资料 |
| 完整复习、期末复习、多份讲义、未指定规模的复习资料、三册或课程图 | `full` | 完整复习、速查、易错点三套源文件与 PDF；课程图；覆盖报告 |
| 总结这个课件、考点总结、简短速查、极简 cheatsheet | `summary` | `summary.tex` 和 `summary.pdf`；覆盖报告 |
| 系统学习、七步笔记、章节笔记 | `notes` | `notes.tex` 和 `notes.pdf`；覆盖报告 |
| 真题整理、冲刺练习、练习卷（按主题、不限时） | `practice` | `practice.tex/pdf` 与独立 `practice-solutions.tex/pdf`；覆盖报告 |
| 模拟卷（限时、有分值的整卷）、再出一套、sample / mock / practice test；给一份老师的样卷或往年卷写详解 | `mock-exam` | 按 [mock-exam.md](references/mock-exam.md)：题目卷 `mock-exam.tex/pdf` 与独立 `mock-exam-solutions.tex/pdf`；样卷出 `sample-test-solutions.tex/pdf`，建议另出重打的 `sample-test.tex/pdf` |

请求“准备复习 PDF 和 cheatsheet”或明确需要学习与考场两册时，默认采用 `study-pack` 两册流程；只请求某一册则只做该册。使用 `study-pack`、`slide-walkthrough` 或 `exam-reference` 前，读 [study-and-exam-pack.md](references/study-and-exam-pack.md)；凡是要做逐页册，必须同时读 [slide-lecture.md](references/slide-lecture.md)。

### 逐页册 = 教授逐页讲课（硬性要求）

逐页册不是摘要，而是课堂讲授：每页原课件下方的讲解，要让没来上课的学生听到教授站在这页前会讲的全部内容。

1. **先拆点**：看每页的渲染图像（不只看提取文本），把标题、每个 bullet 与子 bullet、每个术语、公式、图中的框/箭头/标注、表格行、代码块、例子与数值、强调标记、讲者备注逐一列为知识点 `slide_points`。
2. **再逐点讲**：开场说明本页的位置与要解决的问题；按原页顺序每个知识点一个小节，讲清是什么、为什么、怎么做/怎么来、例子、边界与易错、和前后内容的关系；最后串起全页并给“记住”。小节数量随页面内容变化，不套固定段数。
3. **像教授一样讲透**：每个实质知识点都按“读出原页 → 讲含义 → 讲为什么 → 讲怎么来（补全被跳过的推导）→ 举例 → 边界与易错 → 连起来”讲清楚，通常 200–500 字；**一页课件的讲解不限篇幅**（成品用变高长页），不为凑页数删讲解。开场和收束各 2–4 句；前面页讲过的只一句回指，不重讲。
4. **公式写板书**：所有公式、推导和数值计算都写成独立公式块，一步一行、等号对齐、右侧短注，像老师的黑板板书；正文只讲思路和含义，不在句子里写等式，正文里提到的符号写成行内数学（如 $N$、$D_{k,i}$）。
5. **逐点核对**：运行 `scripts/validate_slide_points.py`，确认每个知识点都有讲解认领、篇幅在上下限之间、正文里没有等式；再回到原页图像逐元素复核漏点与错误。任何一页有漏讲的知识点，逐页册都不算完成。

每页讲解偏薄（每个知识点只有一两句、有数学的页没有板书）、只复述或翻译 bullet、一句话概括整页、跳过图表公式代码、每页套同样三四段、跨页重复讲同一内容、把公式写在正文句子里，都属于不合格的逐页册。Cheatsheet 页数须按上面的确认规则处理，不把课程实例的页数或考试规则写成通用要求。

语言先遵从用户选择。仅在用户授权代选时，按产物与密度建议：**紧凑公式型 cheatsheet 英文优先**，标题、定义、条件、步骤与答题句都用英文，公式保留标准符号；仅对个别繁琐机制或易混区别补简短中文，不逐点附中文译文，也不强制每点两种语言。**明确不限页的详细考场册可建议完整中英组织**：先中文解释，再给英文核心表述和短答。页数与语言独立：一页也可明确选中文偏多或完整双语；不限页也可明确选英文。模式名称不强制某种语言。

用户明确要求的单个产物或章节范围优先，不强制扩展为完整套装。`notes` 可按明确请求适配考研、考公、科研、项目或竞赛；结构见 [note-modes.md](references/note-modes.md)，不默认扩展普通课程复习的范围。

默认参数：`language=auto`、`depth=comprehensive`、`format=latex`、单栏可读排版。支持 `language=auto|zh|en|bilingual`、`depth=concise|comprehensive|deep`、`format=latex|typst|markdown`。`auto` 先询问未明确的语言偏好，不能静默选语言。用户授权代选时，精讲可选中文、紧凑公式纸可选英文加少量中文、不限页详细册可选先中文后英文。公式符号、定理名与标准缩写保留。只在请求影响实质内容且无法推断时澄清。

语言按成品分别确认。英文为主版使用英文标题、公式条件、步骤和答题提示，仅难点酌情加中文；中文偏多版先用中文讲机制，保留英文术语及所需英文答题句；完整双语版先中文解释再英文作答。逐页册与考场册可不同，不自动复制一册的语言选择。

逐页精讲与 cheatsheet 默认采用理工科讲义版式：青色标题、编号小节、浅灰代码/伪代码块、字段或状态表格、浅青“记住”提示框。代码、数据和流程优先块状表达，概念正文与英文答案保留正常正文字体；cheatsheet 坚持标准打印纸张，具体排版见 [walkthrough-style.md](references/walkthrough-style.md)。

默认必须生成 PDF 并保留可编辑源文件。用户选择 Typst 时保留 `.typ`，明确选择 Markdown 或仅聊天时尊重选择，不强制 PDF。语言细则见 [bilingual-writing.md](references/bilingual-writing.md)。

### 封面二维码

默认在成品的封面或第一页放一次小二维码（约 2 cm），链接到本 skill 的仓库 `https://github.com/stevensun1005/fuxi-pdf`，旁边印一行标签和网址：中文成品“用 fuxi-pdf 制作 · 扫码获取这个 skill”，英文成品“Made with fuxi-pdf · scan to get the skill”，双语可两句都印。只放封面或第一页，不放每页；要小，不和标题、正文抢位置。模拟卷题目卷（学校考卷版式）例外：封面右上放约 1.85 cm 的码，每页页眉右上 userid 框旁放约 1 cm 的小码，都不印标签和网址。

- **放**：不带进考场的资料——逐页精讲（学习册）、完整复习包各册、summary、notes、练习卷与答案、模拟卷题目卷与详解、样卷详解，以及它们的 Typst / Markdown 版。
- **不放**：一页或两页的公式纸（按主题或题型、普通或高亮）、紧凑单页 cheatsheet、详细考场册（`exam-reference`，供开卷查阅），以及用户说会带进考场的任何资料。用户把要的东西叫 cheatsheet、速查纸或公式纸时也不放，即使按 `summary` 模式做。
- **怎么放**：[template.tex](assets/latex/template.tex)、[sheet-solutions.tex](assets/latex/sheet-solutions.tex)、[mock-exam.tex](assets/latex/mock-exam.tex) 已含同一段代码并在封面调用 `\skillqr`；标签用 `\renewcommand{\skillqrlabel}{\skillqren}` 换英文；mock-exam.tex 照学校考卷样式放无标签的二维码：封面右上一次，每页页眉右上 userid 框旁再放一个小码。没有模板的成品（如逐页精讲）把模板里“fuxi-pdf 二维码 开始 … 结束”整段复制进导言区，在第 1 张成品页讲解末尾（“记住”框之后）右对齐放 `\skillqr`。Typst 用 [template.typ](assets/typst/template.typ) 的 `skill-qr` 开关，[fuxi-pdf-qr.svg](assets/typst/fuxi-pdf-qr.svg) 与模板、preamble.typ 在同一目录，复制模板时三个文件一起复制；Markdown 没有二维码，保留模板开头（标题信息之后、第一条分隔线之前）那一行标签和网址。
- **去掉**：用户说不要（“不要二维码”“remove the QR code”）时，LaTeX 写 `\skillqrfalse`，Typst 写 `#let skill-qr = false`，Markdown 删掉那一行；用户说某份学习资料要带进考场，那份也去掉。交付时提一次：封面有一个指向本 skill 的二维码，不想要可以去掉。

### 姓名：做给谁就印谁

封面和每页页脚印上这份资料是给谁的：姓名，知道 user id 时一起印。来源只按这个顺序：① 用户明说的名字（“做给朋友 …”“put NAME on it”）；② 用户交来的本人考卷或样卷上印的姓名、user id；③ 都没有就留空，考卷封面留空白填写线，页脚不印名字。不从账号邮箱、git 配置、文件路径或以前的会话里猜；真实姓名和 user id 只出现在用户的输出目录里，不写进公开仓库、示例或本 skill 的文件。

- **LaTeX**：模板都有同一对宏 `\candidatename{Full Name}`、`\candidateid{userid}`（默认空，空时什么都不印）。[template.tex](assets/latex/template.tex)、[sheet-solutions.tex](assets/latex/sheet-solutions.tex) 印在封面和页脚；[mock-exam.tex](assets/latex/mock-exam.tex) 按 [mock-exam.md](references/mock-exam.md) 印在封面姓名栏和页脚；[formula-sheet.tex](assets/latex/formula-sheet.tex)、[formula-sheet-bytype.tex](assets/latex/formula-sheet-bytype.tex) 印在页顶 Name / ID# 线上（考试规定公式纸要写姓名学号时才填，默认空线）。没有模板的成品（如逐页精讲）把模板里“fuxi-pdf 姓名 开始 … 结束”整段复制进导言区，在第一页标题下和页脚用 `\candidatefoot`。封面名字前的标签按成品语言，和二维码标签一样：默认 `\candidatelabelzh`（姓名：），英文成品写 `\renewcommand{\candidatelabel}{\candidatelabelen}`（Prepared for:）。
- **Typst**：[template.typ](assets/typst/template.typ) 的 `#let candidate-name = none`、`#let candidate-id = none` 改成字符串，英文成品把 `candidate-prefix` 改成 `"Prepared for: "`；**Markdown**：把模板里 `Prepared for:` 那行注释换成名字再去掉注释。
- 交付时说一句印了谁的名字、来源是哪一条；没印就说留空了。

### 公式一律真数学排版

每份成品（学习册、逐页精讲、详解、模拟卷、summary、notes，以及 cheatsheet 和公式纸，包括 CS 课的复杂度、概率、集合、逻辑和递推）里的每个公式、符号和变量都用 LaTeX 数学排版：正文里行内写 `$...$`，推导和计算写进板书或 `align*`。不在文本模式里写 `O(n log n)`、`sum_i x_i`、`x^2`、`a_i`、`<=`、`!=`、`sqrt(`、`log2`、`P(A|B)`，也不用 Unicode 的 `≤ ≥ ≠ ∑ √ ∈ ± ∞ ≈ ×` 冒充公式；要写 $O(n\log n)$、$\sum_i x_i$、$x\le y$、$\log_2 n$、$\Pr(A\mid B)$、$\mathbb{R}$、$\lVert x\rVert$、$\mathbb{E}[X]$，同一份资料记号统一（例如全用 $O(\cdot)$ 或全用 $\mathcal{O}(\cdot)$）。代码不是数学：代码、标识符和命令仍用等宽（`\texttt`、代码框）。Typst 用 `$...$`，Markdown 用 `$...$` / `$$...$$`（KaTeX、MathJax）。交付前对每个 `.tex` 运行 `python scripts/check_inline_math.py <file.tex>`，再看渲染图确认公式确实排成了数学；脚本说明见文件开头，查不出的情形仍靠目视。

公式的底色和它所在的框一致：浅蓝、浅黄等有底色的框或行里，行内公式不另垫白底或别的底色（不用 `\colorbox{white}`、`\fcolorbox{..}{white}`、`\hl`、Typst `box(fill: white)` 包公式）。需要一个同样大小的占位盒子时（例如公式纸普通版与高亮版要同处换行），用无边框、不涂色的 `{\setlength{\fboxrule}{0pt}\fbox{..}}`。只有用户要的荧光高亮版才给公式涂色。渲染后放大看有底色的框，公式周围不能露出白块。

### 公式纸：公式多、文字少

公式纸（cheatsheet / formula sheet / study sheet）用公式写满每一面：能写成公式、不等式、箭头关系或对照表的都不用句子；必须写的文字用电报式短语（一条约 8 个英文单词以内），只给少数难点加中文短注。**只放公式，不放例题和代入数字的计算**（含“W1 worked example”式的算例区；考试会给的临界值表也不放，除非用户要）。空间不够先删解释性文字，不缩到看不清、不删公式；空间有余补公式（估计量的 SE/CI、检验统计量、换算与恒等式、适用条件），不补例题，也不放大字号。模拟卷详解引用公式纸时只指向公式节。考试规定公式纸必须**手写**时，成品是供考生照抄的底稿，交付时说明不能直接打印带进考场。

## 输入、文件与环境

1. 登记全部输入：PDF、PPTX、教材、Revision、syllabus、作业、Quiz、往年题、答案；记录角色、讲次、页数、语言及授课顺序依据。接受逐页 OCR/提取文本；没有原件时披露视觉核验限制，不声称已看过原页。
2. 优先遵从用户和当前宿主规定的输出路径；否则在当前工作目录的 `outputs/复习pdf-<课程或源文件名>/` 放成品，`work/复习pdf-<课程或源文件名>/` 放提取文本、逐段笔记、图片和编译中间文件。先建目录，避免生成内容散落在原资料旁。
3. 使用可用的 PDF/PPTX 读取与渲染工具；宿主提供 PDF 转 Markdown 流程时先转换以便检索，同时保留页码映射，公式与图形仍需看原页。允许使用格式专用技能，不继承上游互斥的技能白名单。
4. 提前检查中文字体与 PDF 编译方式。优先 XeLaTeX；可用宿主内置 LaTeX 编译器。Typst 为用户选择或缺少 LaTeX 时可行的替代；报告替代与实际验证结果。若均不可用，保存源文件、继续可做的核验并准确报告 PDF 未完成，不能把草稿说成已完成 PDF。

## 先全局理解，再分段精读

先浏览全部资料，找出讲次、章节边界、概念依赖、公式密集区和考核依据，再建立涵盖所有页的分段图。不能因为文档长而只处理前面几章。

- 主复习正文按 syllabus 明确顺序、讲义内部编号、日期、依赖声明、文件名的优先顺序确定授课顺序；含糊处记录依据与不确定性。
- 在各讲内保留原页顺序；章节笔记的七步结构用于相应知识模块内，不能为套模板重排主复习的讲义。
- 按独立章节/主题分段，不拆开跨页推导、证明或连续例题。每段先保存笔记再全局合并，避免一次性压缩整本课件。
- 每段记录：段编号、源文件和页范围、核心考点、公式及条件、中文与英文概念、代表例题、解题技巧、易错点、需要重绘的图、覆盖疑问。
- 支持并适合委派时，可并行处理独立段，并用不同于写作者的核验者检查合稿；否则顺序处理后单独回到原资料做核验。不要声称独立代理审查已经发生而实际没有执行。

## 来源与覆盖

在确定重点前读 [source-and-priority.md](references/source-and-priority.md)。优先读 Revision、syllabus，再读题目证据；将考试判断标为 `Explicit`（明确说明）、`Observed`（题目中反复出现）、`Inferred`（推断），不可混为教师确认。

为每一页/幻灯片建立 `coverage.csv`，字段如下：

`source_id,lecture_id,page_or_slide,topic,concept_id,importance,disposition,summary_location,explanation_depth,visual_check,citation,notes`

`disposition` 仅用 `covered|duplicate|administrative|blank|uncertain`。跳过重复/行政/空白页必须有理由；`uncertain` 阻止完成声明。正文用 `[Lecture 04, p.17]`、`[Quiz 2, Q3]` 等紧密引用，多来源综合需分别引用。缺失页码不可编造。

运行随附 `scripts/validate_coverage.py <coverage.csv>`。默认检查已给记录的格式、重复键与必要字段；添加 `--inventory inventory.json`（源 ID 到真实页数的 JSON 映射）可额外检查完全缺失、越界和未知来源页。不传 inventory 时不得声称已验证完整覆盖。脚本不验证公式、图形或解释质量，这些仍须回源核对。

## 写作与图解

完整模式使用 [output-schemas.md](references/output-schemas.md) 的结构。核心知识点包含：定义、直觉/用途、机制/推导、前提与边界、例题/应用、易错辨析、引用。Revision 点名的内容和重要概念必须解释充分，不能只出现标题。

- `summary` 保留全范围的考点、公式条件、英语术语、代表题型与技巧，使用清晰短句；压缩深度不能变成省略后半本课件。
- 逐页册按 [slide-lecture.md](references/slide-lecture.md) 逐点讲课；`coverage.csv` 的 `explanation_depth` 记录每页“已讲知识点数/知识点总数”。
- `notes` 采用概念引入 → 核心公式 → 方法速通 → 典型示例 → 真题/实战 → 巩固练习 → 总结复盘。没有真题时写“自编练习”，不能编造学校、年份或题号。
- `practice` 按有证据的题型/考点组织，题目留答题空间，答案另册；可按题型重排，但保留到原讲义的索引。
- **详解对照公式纸**：任务里有考场公式纸时，练习卷和模拟卷的详解按 [formula-sheet-solutions.md](references/formula-sheet-solutions.md) 写：每一步先一字不差地抄公式纸上的原公式并标出位置（`Side N / 第 k 栏 / 标题`），再写每个字母的值，最后代入计算；同时有按主题版和题型版两张公式纸时，两个位置都写。运行 `scripts/check_sheet_formulas.py` 核对。
- 公式必须定义符号与适用条件；图表解释坐标、表头、图例与结论。仅在有助理解时用 TikZ/pgfplots 或 Typst 原生图解，不加入装饰图。
- 渲染并核对涉及公式、矩阵、下标、箭头、图例、表格关系、OCR 异常或空间布局的源页。重绘不了的图保留不确定性，不能凭空补全。
- 使用语义配色、公式框、例题框、练习留白；可用模板见 [note-modes.md](references/note-modes.md)。复制模板到任务目录后编辑，替换演示作者、机构、课程、日期等内容，勿将模板占位符带入成品。

## 完整复习包与模拟题

`full` 默认生成：

- `final-review.tex/pdf`：按授课与源页顺序的完整讲解。
- `quick-reference.tex/pdf`：定义/公式、符号、条件、用途、常见陷阱、来源。
- `mistakes-and-distinctions.tex/pdf`：易混概念、反例、无效捷径与判断提示。
- `course-map.json`、`course-map.mmd`：先以 JSON 作为唯一结构源，再导出 Mermaid，并将一致的图嵌入主 PDF。
- `coverage.csv`、`coverage-report.md`：记录来源、页覆盖、重点覆盖、核验和编译证据。

本地 Mermaid 不可用时，从相同 JSON 生成 LaTeX/Typst 原生层级图，保留 Mermaid 源码；远程渲染会上传课程结构，仅在用户明确同意时使用。

`practice` 与 `mock-exam` 的分界：按主题整理多份真题、不限时的专项练习走 `practice`；限时、有分值的整卷，或给一份现成的卷子逐题写详解，走 `mock-exam`；说不清时问用户要不要时长和分值。

完整模式有足够考核资料或用户要求模拟卷（模拟卷、再出一套、sample / mock / practice test）时，读 [mock-exam.md](references/mock-exam.md)：题量、时长、总分、题型、范围、能否带公式纸、要不要题目卷、有没有本校考卷要照它的格式、封面和页脚印谁的名字（用户不给就留空，不猜）没说的，与语言一轮问齐；先建 `mock-exam-blueprint.md`，再用 [mock-exam.tex](assets/latex/mock-exam.tex) 出无答案的题目卷 `mock-exam.tex/pdf`（学校考卷版式：照片框与 userid 信息框、二维码与校名文字、题号分值表、Instructions，每页右上 userid 框与二维码、左下署名、右下 Page n of N，作答处只留空白、不画横线，选项前不带圆圈，卷末 Extra Space 页），用 [sheet-solutions.tex](assets/latex/sheet-solutions.tex) 写独立详解 `mock-exam-solutions.tex/pdf`。其他模式仅在用户要求时附加模拟卷。

用户交来老师的样卷或往年卷（样卷，sample test / past paper）要详解时，按 mock-exam.md 的流程 B：保留原题号、分值与措辞，逐字抄题，原题号和出处页写在 `\qhead` 标题里，不编分值；重打题目卷时官方时长、分值加 `\officialtrue`；有官方答案时按其方法并标出差异，不把我们的详解称为官方；样卷只留在用户的输出目录。

用户交来本校考卷（封面或页面的照片、PDF、往年卷）时，在 mock-exam.tex 的学校考卷版式上逐项对照原卷调整封面和页眉页脚（信息框各栏、校名文字、考试信息、开闭卷与允许携带、时间各行、标题行、姓名栏、分值表、说明、页脚与页码），交付时列出照搬与未照搬的项。不放校徽（除非用户给了图片）、真实考试编号、座位号、条形码或官方二维码，保留练习标记，自编卷不写学校版权；封面右上与每页页眉放本 skill 的二维码，扫出来是 https://github.com/stevensun1005/fuxi-pdf；见 mock-exam.md 的“照学校考卷的格式”。

题型与权重依次依据 Revision/syllabus、往年题、Quiz/作业、课堂例题。优先原创变式，模拟时长/分数必须标明为设计假设。题目册无答案和泄题引用；答案册含推导、评分点、常错和考点，有课件时考点行附来源讲次与页码；难度和预计用时记在蓝图里。验证答案可解、单选唯一、计算正确、分数相加一致、题目与课程吻合，并运行 `scripts/check_mock_exam.py` 核对题目卷与详解的题号、分值、小问和数字一致（样卷没给分值时它跳过分值核对；只出详解时逐题人工对照原卷）。有公式纸时详解按上面的“详解对照公式纸”写，公式纸改动后重新核对位置。

## 核验、编译与完成

按 [quality-gates.md](references/quality-gates.md) 检查适用门槛。模式适配：`study-pack` 只要求约定的学习册和考场册；`slide-walkthrough`、`exam-reference`、summary/notes/practice/mock-exam 不要求额外生成完整模式的三册或课程图；Typst/Markdown 按所选格式核验。逐页册另须通过 `scripts/validate_slide_points.py` 并完成逐页回源复核。每个交付的 `.tex` 都要通过 `scripts/check_inline_math.py`（正文里没有纯文本或 Unicode 冒充的公式）。只把真正不适用的项目记为 N/A，并说明理由。

核验要回到原资料、逐页台账与分段图，不能只读合稿。记录 `APPROVED|APPROVED_WITH_NOTES|REJECTED`、覆盖发现、准确性/样式发现、缺失与待改项；修正待改项后重新核验。

LaTeX 按需要多遍编译以稳定目录和交叉引用；Typst 通常单遍。所有实际要求的 PDF 均须编译成功，再渲染逐页检查中文缺字、溢出、截断、重叠、公式、图表与留白。文件存在不等于编译成功，编译成功也不等于内容和排版合格。

最终先给成品链接，再简述产物和已验证覆盖数量、排除项及尚存限制；成品带封面二维码时提一句它指向本 skill、可以去掉；印了姓名时说明是谁、来源是哪一条。仅在文件确实已落盘、适用门槛通过时宣称完成；未编译、未视觉核验、无原页等情形必须据实标明。
