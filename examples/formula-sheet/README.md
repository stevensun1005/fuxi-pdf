# 考场公式纸两种排法 + 模拟卷与对照详解：线性代数

[按主题版](formula-sheet.pdf) · [按主题版·高亮](formula-sheet_HL.pdf) · [题型版](formula-sheet-bytype.pdf) · [题型版·高亮](formula-sheet-bytype_HL.pdf) · [模拟卷题目卷](mock-exam.pdf) · [学校格式题目卷](mock-exam-school.pdf) · [对照详解（7 页）](solutions.pdf)

这份示例展示考试只准带“公式”（formulas only）时的一整套做法：同一批内容排成两张公式纸，每张出普通版和高亮版，再配一套模拟卷：不带答案的题目卷和独立详解，详解每一步都写明这条公式在两张纸上的位置。

| 文件 | 内容 |
| --- | --- |
| [formula-sheet.tex](formula-sheet.tex) | **按主题版**：Letter 横向、四栏、1 面。15 个主题小标题（`\hd`），每个公式只出现一次 |
| [formula-sheet-bytype.tex](formula-sheet-bytype.tex) | **题型版**：同样 1 面。4 个大段（`\sd`）、13 个题型块（`\blk`，编号 L1–L3、V1–V2、P1–P4、D1–D3、X1）。每块按解题顺序放齐这类题要用的公式，同一公式在几个块里重复；X1 下方一条横线后是没有标题的补充行 |
| `*_HL.pdf` | 高亮版：同一源文件加 `\def\HLON{}` 编译，版面与普通版完全相同，只多荧光底色 |
| [mock-exam.tex](mock-exam.tex) | 模拟卷**题目卷**（模板 `assets/latex/mock-exam.tex`）：与详解同样的 6 题、同样的数字和分值，共 32 分；时长是练习设计，可带一张公式纸；只留作答空间，不含答案；封面姓名栏右边有指向本 skill 的小二维码（英文标签） |
| [mock-exam-school.tex](mock-exam-school.tex) | 同一套题目卷的**学校格式版**（`\coverstyle{school}`）：6 题、题干和作答空间与 mock-exam.tex 一字不差，只换封面和页眉页脚，共 6 页。封面照一份典型的加拿大大学期末卷排：左上考生标签框（User ID / Name / Seat），右上学校名与 Final Examination / 学期 / 课程代码，考试形式行（Open Book — limited aids）和携带说明，Date / Duration / Exam ID / Sections / Instructors，横线，标题行 “MATH 1806 (Fall 2026): Linear Algebra: Final Exam”，Last Name / First Name，自动生成的 Question / Points / Score 表（Total 32），Instructions；页脚左两行 “MATH 1806 Fall 2026 Final” / “Alex Chen (a2chen) · Practice exam prepared with fuxi-pdf — not an official exam”，右 “Page x of 6”。学校、课程、讲师、考生全是虚构占位，考试编号与座位栏留空，没有校徽；原卷官方二维码的位置（右上角、学校信息块右边）放指向本 skill 的二维码，扫出来是本仓库 |
| [solutions.tex](solutions.tex) | 自编 6 题模拟卷详解（消元与 LU、完全解、投影与最小二乘、Gram–Schmidt、Cramer 与面积、图的关联矩阵），共 19 步“原公式 → 代入值 → 代入计算”，英文答案框；第一页标题下有指向本 skill 的小二维码 |

![按主题版（左）与题型版（右）的高亮版](preview-sheets.png)

![详解里的一步：原公式同时标出两张纸上的位置](preview-solutions.png)

## 这份示例里的选择

- **只写公式**：没有解释句和例子；定义写成公式（如 $u^Tv=0$），证明写成不带文字的连等式（如 $A^TAz=0\Rightarrow\|Az\|^2=0\Rightarrow Az=0$ 一步一行）。短标签（`solvable`、`swap`、`triangle`）保留。
- **条件写在公式前面（红色）**：一个条件只管它开头的那一行，几行都要用就每行都写。条件和它管的公式印在同一行，不会折到上一行末尾。例如 no swaps（$E_{32}E_{31}E_{21}A=U$、$A=LU$；$LDU$ 还要 $u_{ii}\ne0$）、$A,B$ invertible（$(AB)^{-1}$）、$A$ invertible（$(A^{-1})^T$）、$A\in\mathbb R^{n\times n}$（可逆判别）、pivot cols first（$R=\begin{bmatrix}I&F\\0&0\end{bmatrix}$、$N=\begin{bmatrix}-F\\I\end{bmatrix}$）、connected（关联矩阵的秩、回路数、$v-e+\ell=1$）、$r=n$（$A(A^TA)^{-1}A^T$、$(A^TA)^{-1}A^Tb$）、$A=Q$ 与 $A=QR$（两种 $\hat x$）、$\det A\ne0$（Cramer）。
- **两张纸的公式逐字相同**：题型版从按主题版照搬，记号、宏、括号都不改，所以详解的一条原公式能同时对上两张纸。搬完逐条对照：按主题版的每条公式都在题型版的某个块里（不少在几个块里重复）。
- **高亮按考试重要性选**：每种方法的核心公式——$PA=LU$ 与主元乘积求行列式、$x=x_p+x_n$ 与 $\dim N(A)=n-r$、$\dim N(B^T)=e-v+1$、投影与最小二乘、Gram–Schmidt 与 $A=QR$、余子式展开、$2\times2$ 逆与 $A^{-1}=C^T/\det A$、Cramer——不是按模拟卷碰巧用到哪几条。没有真实考试公告，所以是按 18.06 的课程主干判断的。
- **每面排满、主题不拆栏**：按主题版内容较少，正文放大到 12 pt，并在主题之间固定分栏（`\columnbreak`），四栏各放 3–4 个主题；题型版公式有重复，11 pt 已排满（模板默认 8.7 / 9.2 pt，是内容多到正反两面时的字号）。
- **普通版与高亮版逐字同位**：普通版里 `\HL{}` 也是同样大小的白底盒子，所以两版在同一处换行。逐字比对两版 PDF 每个字符的位置，差异为 0（模板 `assets/latex/formula-sheet*.tex` 同样改了）。
- **二维码只放练习用的两份**：题目卷和详解是考前练习，封面或第一页放一次指向本 skill 的小二维码（与模板同一段 `\skillqr` 代码，不要时写 `\skillqrfalse`）；会带进考场的四张公式纸不放。题目卷为放下它，Q1 (a)(b) 的作答框各缩 0.6 cm，仍是 5 页、分页不变。
- **学校格式版只换外壳**：`mock-exam-school.tex` 演示用户交来本校考卷时怎么照搬格式（见 [mock-exam.md](../../references/mock-exam.md)“照学校考卷的格式”）。照搬的元素：考生标签框、右上信息块、考试形式行、时间各行、横线、标题行、姓名栏、分值表、说明列表、页脚两行和 “Page x of N”，全卷黑白；没照搬的：校徽（用文字校名）、考试编号和座位号（留空线）、条形码和官方二维码；另加的：标题下与页脚的练习标记、Duration 后的 practice design；官方二维码的位置换成 fuxi-pdf 二维码（右上角，大小相当）。封面独占第 1 页，所以比简单版多一页（6 页）。
- **详解位置写法**：按主题版写“Side 1 / 第 $k$ 栏 / 标题（第 $n$ 行）”，行号按印出来的行数（含折行）；题型版只写“第 1 面 / 块编号”，补充行写“X1 下方横线后”。

## 来源与许可

内容范围与 [compact-math](../compact-math/README.md) 相同：**MIT OpenCourseWare 18.06SC Linear Algebra, Fall 2011，Gilbert Strang** 的 21 份公开 lecture summaries（Unit I 全部与 Unit II 至 Cramer's Rule），下载地址与 SHA-256 见 [sources.json](../compact-math/sources.json)。公式按讲义重新整理排版，两处原稿笔误的处理与 compact-math 相同（维数加法式用 $S+T$；一般投影矩阵为 $A(A^TA)^{-1}A^T$）。模拟题与数字是本项目自编的练习，不是 MIT 官方试题，也不声称该课程允许带公式纸进考场。

公式纸、模拟卷题目卷、详解的 `.tex` 源稿、PDF 与 PNG 按 [CC BY-NC-SA 4.0](../../licenses/MIT-OCW-math-LICENSE.md) 分发；不含任何用户的私人课程材料。

## 重新生成与核对

在本目录运行（需 TeX 发行版；题目卷和详解用 XeLaTeX，中文字体依次尝试 Microsoft YaHei、Noto Sans CJK SC、SimSun）：

```sh
pdflatex formula-sheet.tex
pdflatex -jobname=formula-sheet_HL "\def\HLON{}\input{formula-sheet}"
pdflatex formula-sheet-bytype.tex
pdflatex -jobname=formula-sheet-bytype_HL "\def\HLON{}\input{formula-sheet-bytype}"
xelatex mock-exam.tex && xelatex mock-exam.tex
xelatex mock-exam-school.tex && xelatex mock-exam-school.tex && xelatex mock-exam-school.tex   # 编到 log 里没有 Rerun 为止
xelatex solutions.tex && xelatex solutions.tex
```

在仓库根目录核对详解里的每一条原公式和两个位置（CI 也运行这一步，并对高亮版 PDF 再跑一次）：

```sh
python scripts/check_sheet_formulas.py examples/formula-sheet/formula-sheet.tex examples/formula-sheet/solutions.tex \
  --sheet-pdf examples/formula-sheet/formula-sheet.pdf \
  --also-sheet examples/formula-sheet/formula-sheet-bytype.tex examples/formula-sheet/formula-sheet-bytype.pdf
```

再核对题目卷和详解：两边题号、每题分值、小问字母和题中数字一致，总分为 32，题目卷里没有答案（CI 也运行这一步）：

```sh
python scripts/check_mock_exam.py examples/formula-sheet/mock-exam.tex examples/formula-sheet/solutions.tex
python scripts/check_mock_exam.py examples/formula-sheet/mock-exam-school.tex examples/formula-sheet/solutions.tex
```

两个脚本只保证“原公式与纸上逐字相同、位置的面和栏对得上”“题目卷与详解对得上”；公式选得对不对、计算对不对另行人工复核，见 [validation.md](validation.md)。公式纸打印选 Letter、横向、100% 实际大小。
